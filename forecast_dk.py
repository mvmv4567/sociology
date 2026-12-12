"""
Religion in Europe, 2036: steps 2 and 3 (forecast with ranges, back-cast).

Run (same folder as religion_dk.py):
  python forecast_dk.py path/to/ZA7503_v3-0-0.dta path/to/Denmark-2036.xlsx

Inputs
  ZA7503_v3-0-0.dta : EVS Trend File 1981-2017 (GESIS), Denmark only is used
  Denmark-2036.xlsx : UN World Population Prospects 2024 (medium variant),
                      Denmark 2036, population by 5-year age group and sex

Outputs
  forecast_2036_all.csv      every scenario, with bootstrap interval
  forecast_2036_summary.csv  central value and ranges per indicator
  backcast.csv               predictions of 2008 and 2017 from earlier waves
  backcast_summary.csv       errors per scenario and benchmark
  cohort_aging_check.csv     does a cohort's level change as it ages? (diagnostic)
  supporting_numbers.csv     every number quoted in the texts that is not in a table above
  backcast_chart.png         (only if matplotlib is installed)
  forecast_chart.png         (only if matplotlib is installed; same numbers as the
                             h_* columns of forecast_2036_summary.csv)

Method in short
  Birth cohorts (10 years) are the unit. Three scenarios:
   S1 cohort + age     : cohorts keep their level, people age, no period drift
   S2 cohort + period  : cohorts keep their level, plus a common linear
                         period trend continued to the target year
   S3 trend            : overall share by year (logit-linear), no cohorts
  Cohorts that are not observed (or have n < 30) in the fitting data get
  their level from an assumption:
   same_as_last   : equal to the youngest estimated cohort
   trend_continues: the cohort-to-cohort slope of the last estimated
                    cohorts (up to three) is continued
  2017 is run three ways because Denmark used mixed modes in 2017:
   adj2017 : all respondents, with separate web and postal dummies estimated in
             the model; predictions are face-to-face equivalent, like the
             waves 1981-2008. This is the headline treatment.
   all2017 : all respondents, no adjustment (sensitivity)
   capi2017: face-to-face respondents only (sensitivity)
  Uncertainty: stratified bootstrap over respondents (B = 200).
  Headline rule (same for every indicator): the scenario with the largest
  mean absolute back-cast error is left out; the other two are weighted
  equally (mean of the scenario means). The excluded scenario is reported
  as an alternative (columns excluded_min and excluded_max).
"""
import sys
import numpy as np
import pandas as pd
from religion_dk import indicators, COUNTRY, COHORT_BINS, COHORT_LABELS

SEED = 2036
B = 200
MIN_N = 30
TARGET_YEAR = 2036
IND_PRIMARY = ["believing_god", "belonging", "practice_monthly"]
IND_ALL = ["believing_god", "believing_importance", "believing_religious_person",
           "belonging", "practice_monthly", "practice_weekly"]

ORDER = COHORT_LABELS  # same eight cohorts as religion_dk.py
BINS = COHORT_BINS
CENTER = {"<=1939": 1930.0, "1940-49": 1944.5, "1950-59": 1954.5,
          "1960-69": 1964.5, "1970-79": 1974.5, "1980-89": 1984.5,
          "1990-99": 1994.5, "2000+": 2009.0}  # 2000+ = born 2000-2018

SCEN = {"age": "S1_cohort_age", "period": "S2_cohort_period", "trend": "S3_trend"}
ASSUMP = ["same_as_last", "trend_continues"]


# ---------------------------------------------------------------- data
def cohort_of(birth):
    return pd.cut(birth, BINS, labels=ORDER).astype(str)


def load(path):
    cols = ["S002EVS", "S003", "S020", "S017", "X002", "mode",
            "F050", "F063", "F034", "F025", "F028"]
    df = pd.read_stata(path, convert_categoricals=False, columns=cols)
    df = df[df["S003"] == COUNTRY].copy()
    df = df.rename(columns={"S002EVS": "wave", "S020": "year", "S017": "w"})
    df.loc[df["X002"] < 1800, "X002"] = np.nan
    df = pd.concat([df, indicators(df)], axis=1)
    return df


def prepare(df):
    d = df.dropna(subset=["X002"]).copy()
    d["cohort"] = cohort_of(d["X002"])
    d["age"] = d["year"] - d["X002"]
    # separate dummies for 2017 respondents interviewed by web (mode 3) or by post (mode 4);
    # their answers differ in opposite directions, so one dummy would average them
    d["mode_web"] = ((d["wave"] == 5) & (d["mode"] == 3)).astype(float)
    d["mode_post"] = ((d["wave"] == 5) & (d["mode"] == 4)).astype(float)
    return d


def population_2036(xlsx):
    t = pd.read_excel(xlsx)
    rows = []
    for _, r in t.iterrows():
        lab = str(r["Age"]).strip()
        total = float(r["M"] + r["F"])
        if lab.endswith("+"):
            ages = [int(lab[:-1])]
        else:
            lo, hi = (int(x) for x in lab.split("-"))
            ages = list(range(lo, hi + 1))
        for a in ages:
            rows.append((a, total / len(ages)))
    pop = pd.DataFrame(rows, columns=["age", "pw"])
    pop = pop[pop["age"] >= 18].copy()  # EVS interviews adults only
    pop["year"] = TARGET_YEAR
    pop["cohort"] = cohort_of(TARGET_YEAR - pop["age"])
    return pop


def wshare(d, ind):
    x = d[[ind, "w"]].dropna()
    return float(np.average(x[ind], weights=x["w"])) if len(x) else np.nan


# ---------------------------------------------------------------- model
def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


def irls(X, y, w, ridge=1e-4, iters=60):
    beta = np.zeros(X.shape[1])
    pen = ridge * np.eye(X.shape[1])
    for _ in range(iters):
        eta = X @ beta
        p = sigmoid(eta)
        v = np.maximum(p * (1 - p), 1e-9)
        z = eta + (y - p) / v
        W = w * v
        new = np.linalg.solve(X.T @ (X * W[:, None]) + pen, X.T @ (W * z))
        if np.max(np.abs(new - beta)) < 1e-8:
            beta = new
            break
        beta = new
    return beta


def design(d, est, kind, use_mode=False):
    cols = [np.ones(len(d))]
    if kind in ("age", "period"):
        for c in est[1:]:
            cols.append((d["cohort"].to_numpy() == c).astype(float))
    if kind == "age":
        cols.append((d["age"].clip(18, 85).to_numpy() - 45) / 10)
    else:  # period and trend
        cols.append((d["year"].to_numpy() - 2000) / 10)
    if use_mode:  # the two mode dummies are always the last columns
        cols.append(d["mode_web"].to_numpy())
        cols.append(d["mode_post"].to_numpy())
    return np.column_stack(cols)


def fit(train, ind, kind, use_mode=False):
    d = train[[ind, "w", "cohort", "age", "year", "mode_web", "mode_post"]].dropna(subset=[ind])
    counts = d["cohort"].value_counts()
    est = [c for c in ORDER if counts.get(c, 0) >= MIN_N]
    X = design(d, est, kind, use_mode)
    w = d["w"].to_numpy()
    w = w / w.mean()
    beta = irls(X, d[ind].to_numpy(float), w)
    return {"kind": kind, "est": est, "beta": beta, "use_mode": use_mode}


def cohort_coef(m, c, assumption):
    est, beta = m["est"], m["beta"]
    coefs = {est[0]: 0.0}
    for i, e in enumerate(est[1:], start=1):
        coefs[e] = beta[i]
    if c in coefs:
        return coefs[c]
    last = est[-1]
    if ORDER.index(c) > ORDER.index(last):
        base = coefs[last]
        if assumption == "same_as_last":
            return base
        use = est[-3:]
        if len(use) < 2:
            return base
        slope = np.polyfit([CENTER[u] for u in use], [coefs[u] for u in use], 1)[0]
        return base + slope * (CENTER[c] - CENTER[last]) / 10
    near = min(est, key=lambda e: abs(CENTER[e] - CENTER[c]))
    return coefs[near]


def predict(m, target, year, assumption):
    b = m["beta"]
    if m["kind"] == "trend":
        return float(sigmoid(b[0] + b[1] * (year - 2000) / 10))
    cc = target["cohort"].map({c: cohort_coef(m, c, assumption)
                               for c in target["cohort"].unique()}).to_numpy()
    t = -3 if m["use_mode"] else -1  # position of the age or period term
    # the mode dummies are set to 0: predictions are face-to-face equivalent
    if m["kind"] == "age":
        eta = b[0] + cc + b[t] * (target["age"].clip(18, 85).to_numpy() - 45) / 10
    else:
        eta = b[0] + cc + b[t] * (year - 2000) / 10
    return float(np.average(sigmoid(eta), weights=target["pw"]))


def all_predictions(train, target, year, ind, use_mode=False):
    out = {}
    for kind, name in SCEN.items():
        m = fit(train, ind, kind, use_mode)
        if kind == "trend":
            out[(name, "-")] = predict(m, target, year, "-")
        else:
            for a in ASSUMP:
                out[(name, a)] = predict(m, target, year, a)
    return out


def resample(train, rng):
    parts = []
    for _, g in train.groupby("wave"):
        parts.append(g.iloc[rng.integers(0, len(g), len(g))])
    return pd.concat(parts)


def scenario_table(train, target, year, ind, rng, label_cols, use_mode=False):
    point = all_predictions(train, target, year, ind, use_mode)
    boots = {k: [] for k in point}
    for _ in range(B):
        res = all_predictions(resample(train, rng), target, year, ind, use_mode)
        for k, v in res.items():
            boots[k].append(v)
    rows = []
    for (scen, a), p in point.items():
        lo, hi = np.percentile(boots[(scen, a)], [2.5, 97.5])
        rows.append(dict(label_cols, indicator=ind, scenario=scen,
                         post2000=a, point=p, lo=lo, hi=hi))
    return rows


# ---------------------------------------------------------------- runs
def run_forecast(df, pop, rng):
    d = prepare(df)
    variants = {"all2017": (d, False),
                "capi2017": (d[~((d["wave"] == 5) & (d["mode"] != 1))], False),
                "adj2017": (d, True)}
    rows = []
    for vname, (train, use_mode) in variants.items():
        for ind in IND_ALL:
            rows += scenario_table(train, pop, TARGET_YEAR, ind, rng,
                                   {"variant": vname}, use_mode)
        print("forecast done:", vname)
    return pd.DataFrame(rows)


def run_backcast(df, rng):
    d = prepare(df)
    rows = []
    for train_waves, tw in [([1, 2, 3, 4], 5), ([1, 2, 3], 4)]:
        train = d[d["wave"].isin(train_waves)]
        tgt_all = d[d["wave"] == tw].copy()
        tgt_all["pw"] = tgt_all["w"]
        year = int(tgt_all["year"].iloc[0])
        last_wave = d[d["wave"] == train_waves[-1]]
        for ind in IND_ALL:
            rs = scenario_table(train, tgt_all, year, ind, rng,
                                {"target_year": year})
            act_all = wshare(tgt_all, ind)
            act_capi = wshare(tgt_all[tgt_all["mode"] == 1], ind) if tw == 5 else np.nan
            locf = wshare(last_wave, ind)
            for r in rs:
                r.update(actual_all=act_all, actual_capi=act_capi, locf=locf)
            rows += rs
        print("backcast done: target", year)
    return pd.DataFrame(rows)


def excluded_scenario(bc, ind):
    """Scenario with the largest mean absolute back-cast error for this
    indicator (error of the scenario mean in each back-cast, then averaged).
    One rule for every indicator; the excluded scenario is reported
    separately as an alternative."""
    g = bc[bc["indicator"] == ind]
    errs = {}
    for scen in SCEN.values():
        e = []
        for yr, gy in g.groupby("target_year"):
            pred = gy[gy["scenario"] == scen]["point"].mean()
            e.append(abs(pred - gy["actual_all"].iloc[0]))
        errs[scen] = float(np.mean(e))
    return max(errs, key=errs.get)


def basis_scenarios(bc, ind):
    ex = excluded_scenario(bc, ind)
    return [s for s in SCEN.values() if s != ex]


def headline(bc, ind, g):
    """Headline numbers: the two scenarios with the smaller back-cast error.
    The centre weights them equally (mean of the scenario means) and uses the
    mode-adjusted treatment of 2017 (variant adj2017: all respondents plus web
    and postal dummies, predicted as face to face, the mode of 1981-2008).
    The ranges h_min, h_max, h_full_lo and h_full_hi cover all three treatments
    of 2017, so the unadjusted and the face-to-face-only results lie inside."""
    ex = excluded_scenario(bc, ind)
    basis = [s for s in SCEN.values() if s != ex]
    ga = g[g["variant"] == "adj2017"]
    b = ga[ga["scenario"].isin(basis)]          # centre: mode-adjusted treatment
    gb = g[g["scenario"].isin(basis)]           # ranges: all three treatments of 2017
    e = g[g["scenario"] == ex]
    out = dict(h_central=float(b.groupby("scenario")["point"].mean().mean()),
               h_min=gb["point"].min(), h_max=gb["point"].max(),
               h_full_lo=gb["lo"].min(), h_full_hi=gb["hi"].max(),
               h_basis="+".join(x.split("_")[0] for x in basis),
               h_excluded=ex.split("_")[0],
               excluded_min=e["point"].min(), excluded_max=e["point"].max())
    for scen in SCEN.values():
        out["mean_" + scen.split("_")[0]] = ga[ga["scenario"] == scen]["point"].mean()
    for v, gv in gb.groupby("variant"):
        out["basis_mean_" + v] = gv.groupby("scenario")["point"].mean().mean()
    return out


def summarize_forecast(fc, bc):
    out = []
    for ind, g in fc.groupby("indicator"):
        r = dict(indicator=ind)
        r.update(headline(bc, ind, g))
        r.update(all_rows_median=g["point"].median(),
                 all_rows_min=g["point"].min(), all_rows_max=g["point"].max())
        out.append(r)
    return pd.DataFrame(out)


def summarize_backcast(bc):
    out = []
    for (yr, ind), g in bc.groupby(["target_year", "indicator"]):
        pts = g["point"]
        actual = g["actual_all"].iloc[0]
        row = dict(target_year=yr, indicator=ind, actual=actual,
                   locf=g["locf"].iloc[0],
                   scenario_min=pts.min(), scenario_max=pts.max(),
                   in_scenario_range=bool(pts.min() <= actual <= pts.max()),
                   in_full_range=bool(g["lo"].min() <= actual <= g["hi"].max()),
                   err_locf_pp=100 * (g["locf"].iloc[0] - actual))
        for scen in SCEN.values():
            s = g[g["scenario"] == scen]["point"]
            row["err_" + scen + "_pp"] = 100 * (s.mean() - actual)
        if yr == 2017:
            row["actual_capi"] = g["actual_capi"].iloc[0]
        out.append(row)
    return pd.DataFrame(out)


def cohort_aging_check(df):
    """Within each birth cohort, how does the share change from wave to wave?
    Slope is in percentage points per decade (cohort ageing and period
    effects cannot be separated here; the point is whether cohorts change
    consistently, which they would if age had a strong effect)."""
    d = prepare(df)
    rows = []
    for ind in IND_ALL:
        for c in ORDER[:-1]:
            sub = d[d["cohort"] == c]
            pts = []
            for y, g in sub.groupby("year"):
                x = g[[ind, "w", "age"]].dropna(subset=[ind])
                if len(x) >= MIN_N:
                    pts.append((y, np.average(x[ind], weights=x["w"]),
                                np.average(x["age"], weights=x["w"]), len(x)))
            if len(pts) >= 3:
                yrs = np.array([p[0] for p in pts], float)
                sh = np.array([p[1] for p in pts])
                rows.append(dict(
                    indicator=ind, cohort=c, waves=len(pts),
                    first_share=sh[0], last_share=sh[-1],
                    mean_age_first=pts[0][2], mean_age_last=pts[-1][2],
                    pp_per_decade=100 * 10 * np.polyfit(yrs, sh, 1)[0]))
    return pd.DataFrame(rows)


def chart(df, fs):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed: skipping chart (pip install matplotlib)")
        return
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    for ax, ind in zip(axes, IND_PRIMARY):
        yrs = sorted(df["year"].unique())
        ax.plot(yrs, [100 * wshare(df[df["year"] == y], ind) for y in yrs],
                "o-", color="black", label="EVS, all respondents")
        capi = df[(df["year"] == 2017) & (df["mode"] == 1)]
        ax.plot([2017], [100 * wshare(capi, ind)], "s", color="grey",
                label="2017, face-to-face only")
        r = fs[fs["indicator"] == ind].iloc[0]
        ax.vlines(2036, 100 * r["h_full_lo"], 100 * r["h_full_hi"], color="tab:red",
                  lw=2, alpha=0.4, label="2036 full range")
        ax.vlines(2036, 100 * r["h_min"], 100 * r["h_max"],
                  color="tab:red", lw=6, label="2036 scenario range")
        ax.plot([2036], [100 * r["h_central"]], "D", color="tab:red")
        ax.set_title("%s (%s)" % (ind, r["h_basis"]))
        ax.set_ylabel("% of adults")
        ax.set_ylim(0, 100)
    axes[0].legend(fontsize=7, loc="lower left")
    fig.tight_layout()
    fig.savefig("forecast_chart.png", dpi=150)
    print("saved forecast_chart.png")


def backcast_chart(bc):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    colors = {"S1_cohort_age": "tab:blue", "S2_cohort_period": "tab:green",
              "S3_trend": "tab:orange"}
    for ax, ind in zip(axes, IND_PRIMARY):
        for i, yr in enumerate([2008, 2017]):
            g = bc[(bc["target_year"] == yr) & (bc["indicator"] == ind)]
            actual = 100 * g["actual_all"].iloc[0]
            ax.hlines(actual, i - 0.4, i + 0.4, color="black", lw=3,
                      label="actual" if i == 0 else None)
            ax.plot(i - 0.3, 100 * g["locf"].iloc[0], "s", color="grey",
                    label="no change" if i == 0 else None)
            for k, (scen, col) in enumerate(colors.items()):
                v = 100 * g[g["scenario"] == scen]["point"].mean()
                ax.plot(i - 0.1 + 0.15 * k, v, "o", color=col,
                        label=scen if i == 0 else None)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["2008\n(fitted 1981-99)", "2017\n(fitted 1981-2008)"])
        ax.set_title(ind)
        ax.set_ylabel("% of adults")
    axes[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig("backcast_chart.png", dpi=150)
    print("saved backcast_chart.png")


def backcast_bias(bc, ind, mode_consistent=False):
    """Mean error (prediction minus actual, pp) over the two back-casts, for
    the headline scenarios of this indicator. With mode_consistent the 2017
    actual value is the face-to-face respondents only, which matches the
    interview mode of the waves the models were fitted on."""
    basis = basis_scenarios(bc, ind)
    g = bc[(bc["indicator"] == ind) & bc["scenario"].isin(basis)]
    errs = []
    for yr, gy in g.groupby("target_year"):
        actual = gy["actual_all"].iloc[0]
        if mode_consistent and yr == 2017:
            actual = gy["actual_capi"].iloc[0]
        errs.append(gy.groupby("scenario")["point"].mean().mean() - actual)
    return 100 * float(np.mean(errs))


def supporting_numbers(df, pop, fc, bc, fs):
    rows = []

    def add(topic, item, value, note=""):
        rows.append(dict(topic=topic, item=item, value=value, note=note))

    cs = pop.groupby("cohort")["pw"].sum() / pop["pw"].sum()
    for c in ORDER:
        add("adult_cohort_share_2036_pct", c, 100 * float(cs.get(c, 0.0)),
            "UN WPP 2024 medium variant, ages 18+")

    d17 = df[df["wave"] == 5]
    for m, n in d17["mode"].value_counts().sort_index().items():
        add("denmark_2017_respondents_by_mode", int(m), int(n),
            "mode 1 = face to face, 3 = web, 4 = postal (variable mode)")
    groups = {"all": d17, "face_to_face": d17[d17["mode"] == 1],
              "web": d17[d17["mode"] == 3], "postal": d17[d17["mode"] == 4]}
    for gname, d in groups.items():
        for ind in IND_PRIMARY:
            add("share_2017_by_mode_pct_" + ind, gname, 100 * wshare(d, ind),
                "n=%d" % d[ind].notna().sum())
    dc = d17.dropna(subset=["X002"]).copy()
    dc["cohort"] = cohort_of(dc["X002"])
    for ind in IND_PRIMARY:
        for c in ORDER[:-1]:
            sub = dc[dc["cohort"] == c]
            add("share_2017_by_cohort_pct_" + ind, c, 100 * wshare(sub, ind),
                "n=%d" % sub[ind].notna().sum())
    d08 = df[df["wave"] == 4]
    for ind in IND_PRIMARY:
        add("share_2008_pct", ind, 100 * wshare(d08, ind), "all respondents")

    # replacement only: 2017 cohort levels held fixed, 2036 cohort structure
    comp17 = dc.groupby("cohort")["w"].sum() / dc["w"].sum()
    for ind in IND_ALL:
        lev = {c: wshare(dc[dc["cohort"] == c], ind) for c in ORDER[:-1]}
        lev["2000+"] = lev["1990-99"]
        add("replacement_only_2017_structure_pct", ind,
            100 * sum(comp17.get(c, 0.0) * lev[c] for c in ORDER),
            "2017 cohort levels x 2017 cohort structure (check, close to the 2017 value)")
        add("replacement_only_2036_structure_pct", ind,
            100 * sum(cs.get(c, 0.0) * lev[c] for c in ORDER),
            "2017 cohort levels x 2036 cohort structure; 2000+ takes the 1990-99 level")

    # church register cross-check (shares of the whole population in the
    # Church of Denmark: Statistics Denmark for 1 Jan 2017; Folkekirken.dk for 1 Jan 2026)
    reg17, reg26 = 75.9, 70.0
    slope = (reg26 - reg17) / 9
    reg36 = reg26 + 10 * slope
    v = d17[d17["F025"] >= 0]
    prot = 100 * v.loc[v["F025"] == 2, "w"].sum() / v["w"].sum()
    other = 100 * v.loc[(v["F025"] > 0) & (v["F025"] != 2), "w"].sum() / v["w"].sum()
    add("register_check", "register share 2017 (pct)", reg17, "Statistics Denmark, Nyt 22780")
    add("register_check", "register share 2026 (pct)", reg26, "Folkekirken.dk")
    add("register_check", "register change per year 2017-2026 (pp)", slope, "")
    add("register_check", "register extrapolated to 2036 (pct)", reg36, "linear, Church of Denmark only")
    add("register_check", "EVS 2017 Protestant share of adults (pct)", prot, "F025 = 2")
    add("register_check", "EVS minus register in 2017 (pp)", prot - reg17, "different populations")
    add("register_check", "EVS 2017 non-Protestant denominations (pct)", other, "F025 > 0 and not 2")
    add("register_check", "comparable any-denomination 2036, low (pct)", reg36 + other,
        "register extrapolation plus other denominations")
    add("register_check", "comparable any-denomination 2036, high (pct)", reg36 + other + (prot - reg17),
        "also adds the 2017 EVS gap to the register")
    rb = fs[fs["indicator"] == "belonging"].iloc[0]
    act17 = 100 * wshare(d17, "belonging")
    add("register_check", "model belonging change per year 2017-2036 (pp)",
        (100 * rb["h_central"] - act17) / 19, "headline central minus 2017")

    for w, g in df.groupby("wave"):
        add("weight_S017_min", int(w), float(g["w"].min()), "Denmark respondents")
        add("weight_S017_max", int(w), float(g["w"].max()), "Denmark respondents")

    w17 = d17.copy()
    capped = w17.assign(w=w17["w"].clip(upper=3))
    unw = w17.assign(w=1.0)
    for ind in IND_PRIMARY:
        add("share_2017_weight_sensitivity_pct_" + ind, "weighted S017", 100 * wshare(w17, ind), "")
        add("share_2017_weight_sensitivity_pct_" + ind, "weights capped at 3", 100 * wshare(capped, ind), "")
        add("share_2017_weight_sensitivity_pct_" + ind, "unweighted", 100 * wshare(unw, ind), "")
    add("share_2017_respondents_with_weight_above_3", "Denmark 2017",
        100 * float((w17["w"] > 3).mean()), "percent of respondents")

    dd = df.dropna(subset=["X002"]).copy()
    dd["cohort"] = cohort_of(dd["X002"])
    cells = []
    for (w, c), gg in dd[dd["wave"] >= 2].groupby(["wave", "cohort"]):
        if c in ORDER[3:7] and gg["practice_monthly"].notna().sum() >= MIN_N:
            cells.append(100 * wshare(gg, "practice_monthly"))
    add("practice_monthly_highest_cell_pct", "cohorts born 1960-99, waves 1990-2017, n>=30",
        max(cells), "highest monthly attendance in any such cohort-wave cell")

    t = fc[fc["post2000"] != "-"].pivot_table(
        index=["indicator", "scenario", "variant"], columns="post2000", values="point")
    diff = (t["trend_continues"] - t["same_as_last"]).abs() * 100
    for ind, val in diff.groupby("indicator").max().items():
        add("post2000_assumption_max_difference_pp", ind, float(val),
            "largest gap between the two assumptions over scenarios and variants")

    for ind in IND_ALL:
        r = fs[fs["indicator"] == ind].iloc[0]
        for tag, mc in [("all2017", False), ("face_to_face2017", True)]:
            bias = backcast_bias(bc, ind, mc)
            add("backcast_bias_pp_vs_" + tag, ind, bias,
                "mean error of the headline scenarios over the 2008 and 2017 back-casts")
            add("error_adjusted_central_pct_vs_" + tag, ind, 100 * r["h_central"] - bias,
                "headline central minus back-cast bias")
            add("widened_range_lo_pct_vs_" + tag, ind,
                100 * r["h_full_lo"] - max(bias, 0),
                "widest range lowered by the bias if it overpredicts")
            add("widened_range_hi_pct_vs_" + tag, ind,
                100 * r["h_full_hi"] - min(bias, 0),
                "widest range raised by the bias if it underpredicts")
    return pd.DataFrame(rows)


def main(dta, xlsx):
    rng = np.random.default_rng(SEED)
    df = load(dta)
    pop = population_2036(xlsx)

    bc = run_backcast(df, rng)
    bc.to_csv("backcast.csv", index=False)
    bs = summarize_backcast(bc)
    bs.to_csv("backcast_summary.csv", index=False)

    fc = run_forecast(df, pop, rng)
    fc.to_csv("forecast_2036_all.csv", index=False)
    fs = summarize_forecast(fc, bc)
    fs.to_csv("forecast_2036_summary.csv", index=False)

    pd.set_option("display.width", 200)
    print("\nBACK-CAST (percentage points, prediction minus actual):")
    cols = ["target_year", "indicator", "actual", "err_locf_pp",
            "err_S1_cohort_age_pp", "err_S2_cohort_period_pp",
            "err_S3_trend_pp", "in_scenario_range", "in_full_range"]
    print(bs[cols].round(3).to_string(index=False))
    print("\nFORECAST 2036, HEADLINE (share of adults):")
    print(fs[["indicator", "h_basis", "h_central", "h_min", "h_max",
              "h_full_lo", "h_full_hi"]].round(3).to_string(index=False))
    ac = cohort_aging_check(df)
    ac.to_csv("cohort_aging_check.csv", index=False)
    print("\nHEADLINE RULE: scenario with the largest back-cast error is left out of the headline:")
    print(fs[["indicator", "h_excluded", "h_basis", "excluded_min", "excluded_max"]]
          .round(3).to_string(index=False))
    print("\nWITHIN-COHORT CHANGE, pp per decade (practice_monthly):")
    print(ac[ac["indicator"] == "practice_monthly"]
          [["cohort", "waves", "first_share", "last_share", "pp_per_decade"]]
          .round(3).to_string(index=False))
    sn = supporting_numbers(df, pop, fc, bc, fs)
    sn.to_csv("supporting_numbers.csv", index=False)
    print("\nBACK-CAST BIAS AND ADJUSTED CENTRE (primary indicators):")
    for ind in IND_PRIMARY:
        g = sn[sn["item"] == ind]
        val = lambda t: float(g[g["topic"] == t]["value"].iloc[0])
        print("  %s: bias %+.1f pp (vs face-to-face 2017: %+.1f), adjusted centre %.1f%% (%.1f%%)"
              % (ind, val("backcast_bias_pp_vs_all2017"),
                 val("backcast_bias_pp_vs_face_to_face2017"),
                 val("error_adjusted_central_pct_vs_all2017"),
                 val("error_adjusted_central_pct_vs_face_to_face2017")))
    chart(df, fs)
    backcast_chart(bc)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python forecast_dk.py data.dta Denmark-2036.xlsx")
    main(sys.argv[1], sys.argv[2])
