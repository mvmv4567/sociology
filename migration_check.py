"""
Religion in Europe, 2036: supplementary migration check (EVS data only).

Run (same folder as religion_dk.py):
  python migration_check.py path/to/ZA7503_v3-0-0.dta

What it does
  1. Compares believing, belonging and practice for three groups of Danish
     respondents: born abroad (G027A = 2), born in Denmark with a parent born
     abroad (V001 or V002 = 0), born in Denmark with both parents born in
     Denmark. These variables exist only in EVS 2008 and 2017.
  2. Reports the gap between immigrants and the both-parents-Danish group with
     a bootstrap 95% interval (B = 500).
  3. What-if: how much the national share would change if the immigrant share
     of adults were higher than in 2017 by 5, 10 or 15 points, holding the
     2017 levels of the two groups fixed, plus one row that uses the official
     2026 adult immigrant share (14.8%). This is arithmetic on 2017 levels,
     not a forecast: it ignores integration, secularisation within groups
     and differences between origin countries.

Outputs: migration_groups.csv, migration_gaps.csv, migration_whatif.csv
"""
import sys
import numpy as np
import pandas as pd
from religion_dk import indicators, COUNTRY

B = 500
SEED = 2036
IND = ["believing_god", "belonging", "practice_monthly"]
DELTAS = [0, 5, 10, 15]  # percentage points added to the 2017 immigrant share
# Official reference (Statistics Denmark, 1 January 2026, population aged 18+):
# immigrants born abroad = 6.1% (Western) + 8.7% (non-Western) = 14.8%.
# Source: DST Nyt of 26 Feb 2026 (table of the adult population by ancestry).
OFFICIAL_2026_ADULT_IMMIGRANT_SHARE = 0.148


def load(path):
    cols = ["S002EVS", "S003", "S017", "G027A", "V001", "V002",
            "F050", "F063", "F034", "F025", "F028"]
    df = pd.read_stata(path, convert_categoricals=False, columns=cols)
    df = df[(df["S003"] == COUNTRY) & df["S002EVS"].isin([4, 5])].copy()
    df = df.rename(columns={"S002EVS": "wave", "S017": "w"})
    df = pd.concat([df, indicators(df)], axis=1)
    parent_abroad = (df["V001"] == 0) | (df["V002"] == 0)
    both_dk = (df["V001"] == 1) & (df["V002"] == 1)
    df["group"] = np.select(
        [df["G027A"] == 2,
         (df["G027A"] == 1) & parent_abroad,
         (df["G027A"] == 1) & both_dk],
        ["born_abroad", "born_dk_parent_abroad", "born_dk_both_parents_dk"],
        default="unknown")
    return df


def wshare(d, ind):
    x = d[[ind, "w"]].dropna()
    return float(np.average(x[ind], weights=x["w"])) if len(x) else np.nan


def boot_gap(a, b, ind, rng):
    xa = a[[ind, "w"]].dropna().to_numpy()
    xb = b[[ind, "w"]].dropna().to_numpy()
    gaps = []
    for _ in range(B):
        ra = xa[rng.integers(0, len(xa), len(xa))]
        rb = xb[rng.integers(0, len(xb), len(xb))]
        gaps.append(np.average(ra[:, 0], weights=ra[:, 1])
                    - np.average(rb[:, 0], weights=rb[:, 1]))
    return np.percentile(gaps, [2.5, 97.5])


def main(path):
    rng = np.random.default_rng(SEED)
    df = load(path)

    rows = []
    for wave, year in [(4, 2008), (5, 2017)]:
        w = df[df["wave"] == wave]
        known = w[w["group"] != "unknown"]
        for g, d in known.groupby("group"):
            share_of_adults = d["w"].sum() / known["w"].sum()
            for ind in IND:
                rows.append(dict(year=year, group=g, indicator=ind,
                                 share=wshare(d, ind),
                                 n=int(d[ind].notna().sum()),
                                 group_share_of_adults=share_of_adults))
    groups = pd.DataFrame(rows)

    gap_rows = []
    for wave, year in [(4, 2008), (5, 2017)]:
        w = df[df["wave"] == wave]
        a = w[w["group"] == "born_abroad"]
        b = w[w["group"] == "born_dk_both_parents_dk"]
        for ind in IND:
            lo, hi = boot_gap(a, b, ind, rng)
            gap_rows.append(dict(year=year, indicator=ind,
                                 gap_pp=100 * (wshare(a, ind) - wshare(b, ind)),
                                 ci_lo_pp=100 * lo, ci_hi_pp=100 * hi))
    gaps = pd.DataFrame(gap_rows)
    groups.to_csv("migration_groups.csv", index=False)
    gaps.to_csv("migration_gaps.csv", index=False)

    # what-if on 2017 levels: immigrants (G027A = 2) versus all born in Denmark
    w17 = df[(df["wave"] == 5) & df["G027A"].isin([1, 2])]
    imm = w17[w17["G027A"] == 2]
    non = w17[w17["G027A"] == 1]
    s0 = imm["w"].sum() / w17["w"].sum()
    wi = []
    for ind in IND:
        p_i, p_n = wshare(imm, ind), wshare(non, ind)
        base = s0 * p_i + (1 - s0) * p_n
        for d in DELTAS:
            s = s0 + d / 100
            p = s * p_i + (1 - s) * p_n
            wi.append(dict(indicator=ind, immigrant_share=100 * s,
                           added_points=d, national_share=100 * p,
                           change_vs_2017_pp=100 * (p - base)))
        s = OFFICIAL_2026_ADULT_IMMIGRANT_SHARE
        p = s * p_i + (1 - s) * p_n
        wi.append(dict(indicator=ind, immigrant_share=100 * s,
                       added_points=100 * (s - s0), national_share=100 * p,
                       change_vs_2017_pp=100 * (p - base)))
    whatif = pd.DataFrame(wi)
    whatif.to_csv("migration_whatif.csv", index=False)

    pd.set_option("display.width", 200)
    print("Groups (weighted shares, n):")
    print(groups.assign(share=(100 * groups["share"]).round(1),
                        group_share_of_adults=(100 * groups["group_share_of_adults"]).round(1))
          .to_string(index=False))
    print("\nGap, born abroad minus both parents Danish (pp, 95% bootstrap interval):")
    print(gaps.round(1).to_string(index=False))
    print("\nWhat-if on 2017 levels (immigrant share of adults in 2017 sample: %.1f%%):"
          % (100 * s0))
    print(whatif.round(1).to_string(index=False))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python migration_check.py path/to/ZA7503_v3-0-0.dta")
    main(sys.argv[1])
