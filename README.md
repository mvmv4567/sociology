# Religion in Europe, 2036: Denmark

Individual assignment. Question: what will religion in Denmark look like in 2036 in terms of believing, belonging and practising? Data: EVS Trend File 1981-2017, five survey waves for Denmark.

## Result

| 2036 | 2017 (survey) | Central model estimate | Range across scenarios and 2017 treatments | Range incl. sampling error | Downside if past overestimates repeat | Register-based check |
|---|---|---|---|---|---|---|
| Believe in God | 51% | 47% | 43 to 50% | 37 to 56% | about 37 to 38% | none |
| Belong to a denomination | 82% | 75% | 69 to 78% | 65 to 82% | about 75% | about 67 to 69% for any denomination (63% for the Church of Denmark alone) |
| Attend services at least monthly | 6.5% | 7.8% | 5 to 9% | 4 to 12% | about 6 to 7% | none |

**These are not probability intervals.** The ranges show how much the answer moves when I change the assumptions and the sampling, nothing more. In the back-cast, the actual 2017 value for belief in God fell outside even the widest range.

**What "central" means.** Each scenario is a logistic model (see Methods). The headline uses the two scenarios with the smaller back-cast error and weights them equally. For belief they give 50% (S2, cohorts plus a common period trend) and 43% (S3, overall trend); 47% is their average, not a most likely value. The excluded scenario (S1, cohorts plus age) gives 51 to 53% for belief, 77 to 80% for belonging and 8.6 to 10.7% for practice; it is an alternative reading, discussed in Methods. "Range across scenarios and 2017 treatments" is the lowest and highest result in the two headline scenarios under all three treatments of the 2017 interview mode (see Methods), so the unadjusted results lie inside it. "Range incl. sampling error" adds bootstrap intervals. In `forecast_2036_summary.csv` the headline numbers are the columns starting with `h_`; the columns `all_rows_*` pool every scenario and are not the headline; `excluded_min` and `excluded_max` give the alternative.

**The downside column is a judgement, not a model result.** It subtracts the average back-cast error of the headline scenarios from the central value (belief 8.6 points, or 9.7 if 2017 is limited to face-to-face interviews; belonging +0.5 and -0.1; practice +1.7 and +1.2). Three caveats: the models for 2036 are already fitted on 2017, so the correction counts the 2017 shock a second time to some degree; the back-casts looked 9 years ahead and the forecast looks 19; and for belief the corrected value (37 to 38%) lies below the lowest scenario (43%). I report it as a stress test: for belief I think the true value is more likely below the central estimate than above it, because both back-casts overshot.

**How I read the results.** Three separate lines of evidence point below the model's central number: the back-casts overshot for belief, the church register falls faster than my belonging estimate, and the register's pattern by origin is consistent with membership declining as new groups, who rarely join, enter the population, even if natives stay put. My judgement is therefore a range, not the central model value: about 38 to 47% for belief, 67 to 75% for belonging and 6 to 8% for monthly attendance (for attendance the back-cast bias is small, so the central value is the better estimate). The reader-facing scenario uses these ranges.

| 2036 | Back-cast bias, all 2017 respondents | Face-to-face 2017 only | Central minus bias | Widened range |
|---|---|---|---|---|
| Believe in God | +8.6 points | +9.7 | 38.0% (36.9%) | 29 to 56% |
| Belong to a denomination | +0.5 | -0.1 | 74.7% (75.4%) | 65 to 82% |
| Attend services at least monthly | +1.7 | +1.2 | 6.1% (6.6%) | 2 to 12% |

Figures in brackets use the face-to-face comparison; the widened range lowers the bottom of the range incl. sampling error by the bias. For belonging the bias is small, so this correction does not change the central value; the church register (next section) is the better warning. The reader-facing text is in `SCENARIO_2036.md`. Charts: `forecast_chart.png` (observed series and 2036 ranges) and `backcast_chart.png` (predictions against actual values for 2008 and 2017).

## External check: church registry

The EVS answer is self-reported ("do you belong to a denomination?"). Statistics Denmark's register counts members of the Church of Denmark (Folkekirken), which covers all ages and is not the same thing as belonging to any denomination (`external_folkekirke_membership.csv`):

- 1 January 2017: 75.9% of the population, a fall of one point from the year before. Among persons of Danish origin the share was 85.9%, among immigrants 8.8% and among descendants of immigrants 6.4%. The EVS 2017 sample shows 78.1% Protestant among adults, so the two sources agree to within about two points.
- 1 January 2026: 70.0% (4,217,476 of 6,025,603). That is a fall of 0.66 points a year since 2017. Folkekirken.dk, on the same page as the 2026 figures (section on membership by origin), names as one of the primary reasons for the fall that "indvandrere og efterkommere ikke bliver medlemmer af folkekirken" (immigrants and descendants do not become members). The 2017 shares by origin above fit this, but my data do not separate it from exits and deaths, so I treat it as a likely reason, not a measured one.

My models have belonging falling from 82% to 75% between 2017 and 2036, about 0.33 points a year, half the pace of the register. Continuing the register's pace gives 63% for the Church of Denmark in 2036. To compare with my definition (any denomination) I add the 3.5% of EVS respondents who name other denominations, which gives about 67%, and about 69% if the 2017 gap between EVS and the register persists (`supporting_numbers.csv`, topic `register_check`). That is at or just below the lowest scenario result (69%) and well below my central estimate of 75%, and it is inside only the lower part of the widest range (65 to 82%). The comparison is rough: the register covers all ages while EVS covers adults, the extrapolation is linear, and the 3.5% for other denominations is held constant although growing immigrant groups would raise it, so the comparable figure could be somewhat higher than 67 to 69%. It still says my belonging estimate is more likely too high than too low.

## Files

| File | Content |
|---|---|
| `MY_FORECAST.md` | My own forecast, written first and not edited afterwards |
| `religion_dk.py` | Step 1: believing, belonging and practice by wave and birth cohort |
| `forecast_dk.py` | Steps 2 and 3: forecast to 2036 with ranges, back-cast, ageing check, charts, supporting numbers |
| `migration_check.py` | Supplementary check: immigrants versus the rest, and a what-if on the immigrant share |
| `results_by_wave.csv`, `results_by_wave_cohort.csv` | Output of step 1 |
| `forecast_2036_all.csv`, `forecast_2036_summary.csv` | Every scenario, and summaries |
| `backcast.csv`, `backcast_summary.csv` | Back-cast results |
| `cohort_aging_check.csv` | Change within each cohort from wave to wave |
| `supporting_numbers.csv` | Every figure quoted in the texts that is not in a table above (cohort shares in 2036, interview modes, denominations, replacement-only results, weights, back-cast bias, register check, effect of the post-2000 assumption) |
| `external_folkekirke_membership.csv` | Church registry figures used in the external check, with sources |
| `migration_groups.csv`, `migration_gaps.csv`, `migration_whatif.csv` | Output of the migration check |
| `forecast_chart.png`, `backcast_chart.png` | Charts |
| `Denmark-2036.xlsx` | UN population by age and sex, Denmark 2036 |
| `SCENARIO_2036.md` | One-page scenario for a general reader |
| `AI_USE_LOG.md` | Log of AI use |
| `requirements.txt`, `.gitignore` | Python packages; data files excluded from git |

## How to reproduce

The EVS microdata are not in this repository (GESIS terms of use). Download `ZA7503_v3-0-0.dta` from GESIS (https://doi.org/10.4232/1.14021, free registration) and then run:

```
pip install -r requirements.txt
python religion_dk.py path/to/ZA7503_v3-0-0.dta
python forecast_dk.py path/to/ZA7503_v3-0-0.dta Denmark-2036.xlsx
python migration_check.py path/to/ZA7503_v3-0-0.dta
```

All scripts must be in the same folder, and the output files are written there. The random seed is fixed, so results repeat exactly. Versions on my machine, taken from my PowerShell output: Python 3.14.7, pandas 3.0.6, numpy 2.5.3 and matplotlib 3.11.2. `requirements.txt` sets only lower bounds.

## Data

- EVS Trend File 1981-2017, ZA7503, version 3.0.0 (GESIS). Denmark (S003 = 208): 8,104 respondents in 1981 (1,182), 1990 (1,030), 1999 (1,023), 2008 (1,507) and 2017 (3,362). Earlier waves are face to face. In 2017 Denmark used mixed modes: 1,696 face-to-face, 1,255 web, 411 postal.
- United Nations, World Population Prospects 2024, medium variant: Denmark 2036, population by 5-year age group and sex (file retrieved 26.11.2026). It is used only for the age structure of adults in 2036.
- Survey weight S017 is used throughout. Weighting matters: for 2017 the weighted shares are 50.8% (belief), 81.5% (belonging) and 6.5% (monthly attendance), against 55.2%, 83.2% and 9.4% unweighted. A few respondents carry large weights (up to 5.08, and 4.8% of respondents above 3), but capping the weights at 3 changes the shares by less than 0.2 points (`supporting_numbers.csv`), so the difference comes from the weighting itself and not from a handful of extreme weights.

## Indicators

Definitions follow the value codes in the ZA7503 variable report. Negative codes (missing) are dropped per indicator.

| Dimension | Main indicator | Robustness indicators |
|---|---|---|
| Believing | Believes in God (F050 = 1) | God important, 6-10 on 1-10 scale (F063); calls self religious (F034 = 1) |
| Belonging | Belongs to a denomination (F025 > 0) | |
| Practice | Attends services at least monthly (F028 = 1-3) | At least weekly (F028 = 1-2) |

All indicators cover every religion and denomination, not only Christianity. The belief and practice questions are not tied to a faith, and belonging counts any denomination listed in F025 (Catholic, Protestant, Orthodox, Jewish, Muslim, Hindu, Buddhist, other Christian, other). In the Danish sample the groups are mostly Protestant: in 2017, 78.1% of respondents named a Protestant denomination, 18.5% none, 0.9% Muslim, 0.2% Buddhist and 2.4% other (weighted). Non-Christian groups are too small for separate estimates.

Birth cohorts, the same in `religion_dk.py` and `forecast_dk.py`: up to 1939, then by decade to 1990-99, and 2000+ (born 2000-2018, the adults of 2036 not yet in any survey; empty in EVS). Some cohort cells are small, especially for the youngest cohorts in early waves: 12 of 174 cohort-wave-indicator cells in `results_by_wave_cohort.csv` have fewer than 30 respondents and are flagged `reliable = False`. The thresholds above are my own choices.

## Methods

Three scenarios, each fitted as a weighted logistic regression:

- **S1 cohort + age:** cohorts keep their level, people age, no period drift.
- **S2 cohort + period:** cohorts keep their level, plus a common linear period trend carried to 2036.
- **S3 trend:** the overall share by year, ignoring cohorts.

Cohorts with fewer than 30 respondents in the fitting data get their level from an assumption: equal to the youngest estimated cohort, or the cohort-to-cohort slope of the last three estimated cohorts continued. The 2036 population is built from the UN table: ages 18 and over, each 5-year group spread evenly over single ages, birth year taken as 2036 minus age. The 15-19 group contributes ages 18 and 19 only.

**Interview mode in 2017.** The waves 1981-2008 are all face to face. In 2017, web and postal respondents differ from face-to-face respondents in opposite directions: postal respondents are more religious (62.7% believe in God, 10.1% attend monthly) and web respondents less (50.4% and 4.0%), against 48.6% and 7.6% face to face. The headline treatment therefore adds two separate dummies, one for web and one for postal, to the model and predicts with both at zero, as if face to face, so the series stays comparable. Two sensitivities are also run, all respondents with no adjustment and face-to-face respondents only, and the ranges in the Result section cover all three treatments. The central value for belonging is 75% with the dummies, 75% with face-to-face respondents only and 72% with no adjustment; for belief it is 46.4 to 46.6% and for practice 6.3 to 7.8%. Uncertainty comes from a stratified bootstrap (200 resamples, by wave) that treats the survey weights as fixed.

**Headline rule, identical for every indicator.** The scenario with the largest mean absolute back-cast error is left out and the other two count equally. S1 is left out for belief in God, belonging and practice (its average errors are 10.2, 4.1 and 2.7 points, against 8.8, 1.2 and 1.5 for S2). For two of the secondary belief indicators (God important, religious person) the rule leaves out S3 instead. The ageing check (`cohort_aging_check.csv`) shows that attendance within a cohort rises by about 0.45 to 1.9 points per decade in all cohorts except the oldest, and belief rose within the 1950s and 1960s cohorts, so an age effect cannot be ruled out; that is why S1 is reported as an alternative.

## Back-cast

Models fitted on 1981-2008 predict 2017, and models fitted on 1981-1999 predict 2008. Both use the observed age structure of the target wave, which a real forecast does not have, so the back-casts flatter the models. Error is prediction minus actual, in percentage points, across the three scenarios.

| Indicator | 2008 | 2017 (all respondents) | "No change" benchmark (2008, 2017) |
|---|---|---|---|
| Believe in God | +4.8 to +8.8 | +10.2 to +11.9 | +6.0, +12.1 |
| Belong | -1.2 to +3.9 | +1.7 to +4.3 | +2.4, +6.0 |
| Practice monthly | +1.3 to +3.2 | +1.2 to +2.7 | +2.3, +3.1 |

For belonging and practice, the scenarios have a smaller absolute error than "no change" in 10 of 12 comparisons; the two exceptions are S1 in 2008. For belief in God the models add little: in 2008 two of the three were worse than "no change" (S1 +8.8 and S2 +7.4 against +6.0, while S3 +4.8 was better), and in 2017 all three were only slightly better (+10.2 to +11.9 against +12.1). All errors have the same sign, which points to bias rather than noise. See `backcast_chart.png`.

**Interview mode.** The waves the models were fitted on were all face to face, whereas 2017 mixes modes. Comparing the same predictions with the face-to-face part of 2017 only (columns `actual_capi` in `backcast.csv`):

| 2017 error against face-to-face respondents | S1 | S2 | S3 |
|---|---|---|---|
| Believe in God | +13.9 | +12.5 | +14.1 |
| Belong | +2.9 | +0.3 | +1.1 |
| Practice monthly | +1.1 | +0.1 | +1.6 |

So much of the apparent bias for belonging and practice is a mode artefact, while for belief the overestimate is even larger.

## Supplementary migration check

The UN projection has no breakdown by origin, so `migration_check.py` uses EVS alone to see how much it could matter. The variables for place of birth (G027A) and parents' place of birth (V001, V002) exist only in the 2008 and 2017 waves. In 2017, 266 respondents were born abroad (9.2% of the weighted sample).

Gap in 2017, born abroad minus born in Denmark with both parents born in Denmark (percentage points, 95% bootstrap interval): believing in God +20.4 (11.9 to 27.2), belonging to a denomination -41.5 (-49.4 to -33.1), monthly attendance +8.5 (3.1 to 14.2). The signs are the same in 2008. The groups are small and mix many countries of origin, so these are rough differences.

What-if: holding the 2017 levels of the two groups fixed, every 5 points added to the immigrant share moves the national figure by about +1.0 points for belief, -2.0 for belonging and +0.4 for monthly attendance. Statistics Denmark reports that on 1 January 2026 immigrants born abroad were about 14.8% of adults (6.1% Western and 8.7% non-Western origin), above the 9.2% in the 2017 sample. Re-weighting to that share gives belief 52.0% (+1.1), belonging 79.2% (-2.3) and monthly attendance 7.0% (+0.5) relative to 2017. This is arithmetic on 2017 levels, not a forecast: it ignores integration, change within groups and differences between countries of origin. I did not find a projected immigrant share for 2036, so the +5, +10 and +15 point rows stand in for it.

Source for the 2026 share: Statistics Denmark, Nyt of 26 February 2026 (adult population by ancestry, 1 January 2026), and the subject page on immigrants and descendants, https://www.dst.dk/da/Statistik/emner/borgere/befolkning/indvandrere-og-efterkommere. Statistics Denmark's categories (immigrants born abroad; descendants; Danish origin defined through parents) do not match the EVS groups exactly.

## Interpretation: what the sociology of religion adds

**Generational replacement.** Voas (2009) analysed the European Social Survey and found that in every country surveyed each generation is less religious than the last. Voas and Doebler (2011) analysed three EVS waves (1990, 1999, 2008) and concluded that societies change religiously mainly because older people are replaced by younger people with different characteristics, not because individuals change. The Danish cohort pattern fits this: in 2017, 71% of those born before 1940 believed in God, against 36% of those born in the 1990s. By 2036 about 4% of adults will have been born before 1950 and about 58% in 1980 or later (`supporting_numbers.csv`).

How much does replacement alone matter? Holding every cohort at its 2017 level and only changing the age structure to that of 2036 gives belief 46.2% (from 50.8%, minus 4.7 points), belonging 80.4% (from 81.5%, minus 1.2) and monthly attendance 6.15% (from 6.5%, minus 0.3). But the cohort-and-period model S2 gives about 50% for belief in 2036, almost the same as 2017, because belief rose within the 1950s and 1960s cohorts as they aged and this offsets replacement; S3, the plain trend, gives 43%. My central 47% is the average of these two and merely lies close to the replacement-only figure; that is a coincidence and not a confirmation. Likewise the fall of belonging to 75% comes from the continuing downward trend across cohorts in S2 and S3, not from replacement.

Within cohorts the picture is mixed (`cohort_aging_check.csv`): belief rose in the 1950s and 1960s cohorts (about +5 points per decade, from 42% to 63% and from 41% to 60%), fell within the oldest cohort (-3.6 points per decade) and was flat in the 1970s cohort; belonging fell slightly within every cohort (-0.7 to -2.8 points per decade); monthly attendance rose by 0.45 to 1.9 points per decade in all cohorts except the oldest. Part of the national pattern therefore comes from change within generations, which could be ageing or the times.

**Fuzzy fidelity and belonging without believing.** Voas (2009) describes a large group that is neither clearly religious nor clearly unreligious ("fuzzy fidelity"), which rises and then falls over a very long period. Storm (2009) identifies "belonging without believing" as one of its types. Denmark in 2017 looks like this: 82% belong to a denomination, 51% believe in God, 22% rate God's importance 6 or higher, and 6.5% attend monthly. Belonging is therefore partly nominal.

**The Danish context: cultural religion.** Zuckerman (2008) argues that Denmark and Sweden are among the least religious countries in the world, yet most people remain members of the Lutheran national church and use it for baptisms, weddings and funerals; the majority "belong without believing", and he calls this "cultural religion". Among his explanations are the religious monopoly of a state-subsidised church and the security of a stable society. This fits my data, where belonging (82%) is far above belief (51%) and practice (6.5%). It has two implications for the forecast. Belonging that rests on habit and national identity can persist for a long time without belief, which is why it falls more slowly than belief in my models. But it is not renewed by new groups: in the register, 85.9% of persons of Danish origin were members in 2017 against 8.8% of immigrants, and Folkekirken.dk names the fact that immigrants and descendants do not become members as one of the primary reasons for the fall. A cultural membership that new residents do not take up can decline through composition even if natives stay put. The register by origin is consistent with this but does not prove it (it is not separated here from exits and deaths), and my models, fitted mostly to natives, would not capture it. That is a further reason to think my belonging figure is more likely too high than too low.

**Existential security.** Norris and Inglehart (2004) argue that religiosity is sustained by insecurity and declines in secure, prosperous societies. This is the mechanism behind my initial expectation that crises would raise religiosity. The data do not show it: belief was lower in 2017 than in 2008, after the financial crisis. One crisis and one wave cannot test the thesis, but it gives no support for a rise, and it implies that a secure society like Denmark keeps secularising.

These readings are consistent with the results, not tests of the theories.

## Limitations

1. The fall in belief in 2017 was not predicted. The central value for belief is probably too high; with the average back-cast error removed it would be about 37 to 38%, a stress test and not a model result (see the Result section).
2. Five waves nine years apart, extrapolated 19 years. For belief the scenarios give 52% (S1), 50% (S2) and 43% (S3), and the data cannot decide between them. The back-casts looked only 9 years ahead and are two tests, so they say little about errors at 19 years.
3. Self-reported belonging in EVS is not the same as registered membership. The register of the Church of Denmark fell by 0.66 points a year between 2017 and 2026, twice the pace in my models, and a register-based extrapolation gives about 67 to 69% for any denomination in 2036 against my 75% (see the external check).
4. 2017 is mixed mode. Face-to-face respondents alone also show low belief (49%) and the mode mix is similar across cohorts, but the break cannot be fully separated from real change. The mode dummies remove the average difference between web or postal and face-to-face answers within 2017, assuming it is the same for all cohorts.
5. Age, cohort and period cannot be separated. This affects the practice forecast and also belief, which rose within the middle cohorts as they aged; S1 treats that rise as an age effect, S2 as a common period trend, and the headline leaves S1 out because of its back-cast errors.
6. About 28% of adults in 2036 are born in 2000 or later and are not observed. The two assumptions about them differ by less than 0.5 points for the three main indicators (`supporting_numbers.csv`). A level 6 points lower would move national belief by about 1.7 points.
7. The UN projection has no breakdown by ancestry (see the migration check), bootstrap intervals treat survey weights as fixed, and indicator thresholds are my own.
8. The ranges are not probability intervals, and the downside correction rests on two back-casts. The back-casts do not test the mode-dummy model (the earlier waves have no mixed modes) or the averaging of S2 and S3, only the three scenarios themselves.

## My initial forecast and how it compares

`MY_FORECAST.md` itself stays unchanged.

**What I expected for 2036.** Belief in God and belonging to a denomination would rise, and practice would stay at about the same level. My reasoning was that people turn to religion in response to crises and that migration adds more religious residents. I knew that Danes are not very devout today, by both belief and belonging, but I thought this trend could turn. Even if millennials, Generation Z and Generation Alpha show little religious inclination in Denmark now, a global trend might pick them up later.

**How the results compare.**

| Dimension | My expectation | 2017 (survey) | 2036 result: central (range across scenarios) | Verdict |
|---|---|---|---|---|
| Believing | Rises | 51% | 47% (43 to 50%) | Not supported. Only the excluded age-effect scenario (S1) gives a small rise, 51 to 53% |
| Belonging | Rises | 82% | 75% (69 to 78%) | Not supported: even S1 gives 77 to 80%, below 2017, and the church register falls faster still |
| Practice | About the same | 6.5% | 7.8% (5 to 9%) | Broadly consistent: monthly attendance stays low, with a small rise in the models |

**Where the data agree and disagree.** The data agree that Denmark stays modestly religious, with low practice. They do not show a rise in belief or belonging. The migration check partly supports my reasoning about migration, and the effect is small: immigrants believe and attend more often, but they belong to a denomination less often, so re-weighting to today's immigrant share moves belief by about +1 point and practice by about +0.5, while belonging moves by about -2. The idea that a global trend will pick up the younger generations cannot be tested with these data. The youngest generation in the survey (born since 1980) was the least religious in 2017 (38% believed in God), and the models do not allow for a reversal. The back-cast also shows that earlier waves overestimated belief in 2017, so a rise is the less likely direction here, but a turn in the trend cannot be ruled out from five survey waves.

## Use of AI tools

I used Claude (Anthropic, claude.ai) for guidance on obtaining the data, for writing the Python scripts and for drafting the README and scenario texts. I wrote `MY_FORECAST.md` myself in advance and did not change it after committing. The full log, with prompts, my handling of the output and source checks, is in `AI_USE_LOG.md`.

## Sources

- Gedeshi, I., Zulehner, P. M., Rotman, D. et al. (2022). EVS Trend File 1981-2017 (ZA7503; version 3.0.0). GESIS, Cologne. https://doi.org/10.4232/1.14021
- United Nations, Department of Economic and Social Affairs, Population Division. World Population Prospects 2024, medium variant.
- Statistics Denmark. Immigrants and descendants (subject page, updated 12.02.2026), and Nyt of 26 February 2026.
- Statistics Denmark, Nyt of 24 February 2017 (Church of Denmark membership, 1 January 2017), https://www.dst.dk/nyt/22780; Folkekirken.dk, membership statistics for 1 January 2026 (compiled by Statistics Denmark from the CPR register), https://www.folkekirken.dk/om-folkekirken/statistik-om-folkekirken/medlemmer
- Voas, D. (2009). The rise and fall of fuzzy fidelity in Europe. European Sociological Review, 25(2), 155-168. https://doi.org/10.1093/esr/jcn044
- Voas, D., & Doebler, S. (2011). Secularization in Europe: Religious change between and within birth cohorts. Religion and Society in Central and Eastern Europe, 4(1), 39-62.
- Storm, I. (2009). Halfway to heaven: Four types of fuzzy fidelity in Europe. Journal for the Scientific Study of Religion, 48(4), 702-718.
- Zuckerman, P. (2008). Society without God: What the Least Religious Nations Can Tell Us About Contentment. New York: New York University Press.
- Norris, P., & Inglehart, R. (2004). Sacred and Secular: Religion and Politics Worldwide. Cambridge: Cambridge University Press.
