# Religion in Europe, 2036: Denmark

Individual assignment. Question: what will religion in Denmark look like in 2036 in terms of believing, belonging and practising? Data: EVS Trend File 1981-2017, five survey waves for Denmark.

## Result

| 2036 | 2017 (survey) | Central | Range across scenarios | Widest range |
|---|---|---|---|---|
| Believe in God | 51% | 50% | 43 to 53% | 37 to 57% |
| Belong to a denomination | 82% | 77% | 69 to 79% | 65 to 83% |
| Attend services at least monthly | 6.5% | 7.5% | 5 to 9% | 4 to 12% |

"Central" is the median of all scenario results for that indicator. The "widest range" adds bootstrap intervals. For practice the central value and ranges leave out scenario S1 (see Methods); S1 alone gives 8.6 to 10.5%.

The back-cast (below) shows that these ranges are too narrow for belief in God. Earlier waves did not predict the fall seen in 2017, and the central value is probably biased upward. The reader-facing text is in `SCENARIO_2036.md`.

## Files

| File | Content |
|---|---|
| `MY_FORECAST.md` | My own forecast, written first and not edited afterwards |
| `religion_dk.py` | Step 1: believing, belonging and practice by wave and birth cohort |
| `forecast_dk.py` | Steps 2 and 3: forecast to 2036 with ranges, back-cast, ageing check, chart |
| `results_by_wave.csv`, `results_by_wave_cohort.csv` | Output of step 1 |
| `forecast_2036_all.csv`, `forecast_2036_summary.csv` | Every scenario, and summaries |
| `backcast.csv`, `backcast_summary.csv` | Back-cast results |
| `cohort_aging_check.csv` | Change within each cohort from wave to wave |
| `forecast_chart.png` | Observed series and 2036 ranges |
| `migration_check.py` | Supplementary check: immigrants versus the rest, and a what-if on the immigrant share |
| `migration_groups.csv`, `migration_gaps.csv`, `migration_whatif.csv` | Output of the migration check |
| `Denmark-2036.xlsx` | UN population by age and sex, Denmark 2036 |
| `SCENARIO_2036.md` | One-page scenario for a general reader |

## How to reproduce

The EVS microdata are not in this repository (GESIS terms of use). Download `ZA7503_v3-0-0.dta` from GESIS (https://doi.org/10.4232/1.14021, free registration) and then run:

```
pip install -r requirements.txt
python religion_dk.py path/to/ZA7503_v3-0-0.dta
python forecast_dk.py path/to/ZA7503_v3-0-0.dta Denmark-2036.xlsx
```

Both scripts must be in the same folder. The random seed is fixed, so results repeat exactly.

## Data

- EVS Trend File 1981-2017, ZA7503, version 3.0.0 (GESIS). Denmark (S003 = 208): 8,104 respondents in 1981 (1,182), 1990 (1,030), 1999 (1,023), 2008 (1,507) and 2017 (3,362). Earlier waves are face to face. In 2017 Denmark used mixed modes: 1,696 face-to-face, 1,255 web, 411 postal.
- United Nations, World Population Prospects 2024, medium variant: Denmark 2036, population by 5-year age group and sex (file retrieved 26.11.2026). It is used only for the age structure of adults in 2036.

## Indicators

Definitions follow the value codes in the ZA7503 variable report. Negative codes (missing) are dropped per indicator. Weights: S017.

| Dimension | Main indicator | Robustness indicators |
|---|---|---|
| Believing | Believes in God (F050 = 1) | God important, 6-10 on 1-10 scale (F063); calls self religious (F034 = 1) |
| Belonging | Belongs to a denomination (F025 > 0) | |
| Practice | Attends services at least monthly (F028 = 1-3) | At least weekly (F028 = 1-2) |

All indicators cover every religion and denomination, not only Christianity. The belief and practice questions are not tied to a faith, and belonging counts any denomination listed in F025 (Catholic, Protestant, Orthodox, Jewish, Muslim, Hindu, Buddhist, other Christian, other). In the Danish sample the groups are mostly Protestant: in 2017, 78.1% of respondents named a Protestant denomination, 18.5% none, 0.9% Muslim, 0.2% Buddhist and 2.4% other (weighted). Non-Christian groups are too small for separate estimates.

Birth cohorts: up to 1939, then by decade to 1990-99, and 2000+ (born 2000-2018, the adults of 2036 not yet in any survey). The thresholds above are my own choices.

## Methods

Three scenarios, each fitted as a weighted logistic regression:

- **S1 cohort + age:** cohorts keep their level, people age, no period drift.
- **S2 cohort + period:** cohorts keep their level, plus a common linear period trend carried to 2036.
- **S3 trend:** the overall share by year, ignoring cohorts.

Cohorts with fewer than 30 respondents in the fitting data get their level from an assumption: equal to the youngest estimated cohort, or the cohort-to-cohort slope of the last three estimated cohorts continued. The 2036 population is built from the UN table: ages 18 and over, each 5-year group spread evenly over single ages, birth year taken as 2036 minus age. The 15-19 group contributes ages 18 and 19 only.

Each run is repeated with all 2017 respondents and with face-to-face respondents only. Uncertainty comes from a stratified bootstrap (200 resamples, by wave). For practice, S1 is left out of the central value and range because it did worst in the back-cast, and shown as an upper bound. The ageing check shows, however, that attendance within a cohort rises by about 0.5 to 1.9 points per decade in all cohorts except the oldest, so the age effect cannot be ruled out.

## Back-cast

Models fitted on 1981-2008 predict 2017, and models fitted on 1981-1999 predict 2008, using the observed age structure of the target wave. Error is prediction minus actual, in percentage points, across the three scenarios.

| Indicator | 2008 | 2017 | "No change" benchmark (2008, 2017) |
|---|---|---|---|
| Believe in God | +4.8 to +8.8 | +10.2 to +11.9 | +6.0, +12.1 |
| Belong | -1.2 to +3.9 | +1.7 to +4.3 | +2.4, +6.0 |
| Practice monthly | +1.3 to +3.2 | +1.2 to +2.7 | +2.3, +3.1 |

For belonging and practice the models beat the "no change" benchmark in most cases. For belief they barely do, and the actual 2017 value lies outside even the widest range. The errors all have the same sign, which points to bias rather than noise.

## Supplementary migration check

The UN projection has no breakdown by origin, so `migration_check.py` uses EVS alone to see how much it could matter. The variables for place of birth (G027A) and parents' place of birth (V001, V002) exist only in the 2008 and 2017 waves. In 2017, 266 respondents were born abroad (9.2% of the weighted sample).

Gap in 2017, born abroad minus born in Denmark with both parents born in Denmark (percentage points, 95% bootstrap interval): believing in God +20.4 (11.9 to 27.2), belonging to a denomination -41.5 (-49.4 to -33.1), monthly attendance +8.5 (3.1 to 14.2). The signs are the same in 2008. The groups are small and mix many countries of origin, so these are rough differences.

What-if: holding the 2017 levels of the two groups fixed, every 5 points added to the immigrant share moves the national figure by about +1.0 points for belief, -2.0 for belonging and +0.4 for monthly attendance. Statistics Denmark reports that on 1 January 2026 immigrants born abroad were about 14.8% of adults (6.1% Western and 8.7% non-Western origin), above the 9.2% in the 2017 sample. Re-weighting to that share gives belief 52.0% (+1.1), belonging 79.2% (-2.3) and monthly attendance 7.0% (+0.5) relative to 2017. This is arithmetic on 2017 levels, not a forecast: it ignores integration, change within groups and differences between countries of origin. I did not find a projected immigrant share for 2036, so the +5, +10 and +15 point rows stand in for it.

Source for the 2026 share: Statistics Denmark, Nyt of 26 February 2026 (adult population by ancestry, 1 January 2026), and the subject page on immigrants and descendants, https://www.dst.dk/da/Statistik/emner/borgere/befolkning/indvandrere-og-efterkommere. Statistics Denmark's categories (immigrants born abroad; descendants; Danish origin defined through parents) do not match the EVS groups exactly.

## Limitations

1. The fall in belief in 2017 was not predicted. The 2036 central value for belief is probably too high; if the 2017 error repeated it would be near 40%.
2. Five waves nine years apart, extrapolated 19 years. Scenarios S1/S2 and S3 disagree about belief (50-52% against 43%) and the data cannot decide between them.
3. 2017 is mixed mode. Face-to-face respondents alone also show low belief (49%), and the mode mix is similar across cohorts, but the break cannot be fully separated from real change.
4. Age, cohort and period cannot be separated, which mainly affects the practice forecast.
5. About 28% of adults in 2036 are born in 2000 or later and are not observed. The assumptions about them move results by less than 0.5 points. A level 6 points lower would move national belief by about 1.7 points.
6. The UN projection has no breakdown by ancestry (see the migration check above), bootstrap intervals treat survey weights as fixed, and indicator thresholds are my own.

## My initial forecast and how it compares


**What I expected for 2036.** Belief in God and belonging to a denomination would rise, and practice would stay at about the same level. My reasoning was that people turn to religion in response to crises and that migration adds more religious residents. I knew that Danes are not very devout today, by both belief and belonging, but I thought this trend could turn. Even if millennials, Generation Z and Generation Alpha show little religious inclination in Denmark now, a global trend might pick them up later.

**How the results compare.**

| Dimension | My expectation | 2017 (survey) | 2036 result: central (scenario range) | Verdict |
|---|---|---|---|---|
| Believing | Rises | 51% | 50% (43 to 53%) | Not supported by the central estimate. A rise is only inside the widest range (up to 57%) |
| Belonging | Rises | 82% | 77% (69 to 79%) | Not supported: no scenario is clearly above 2017 (highest 83% in the widest range) |
| Practice | About the same | 6.5% | 7.5% (5 to 9%) | Consistent: monthly attendance stays low |

**Where the data agree and disagree.** The data agree that Denmark stays modestly religious, with low practice. They do not show a rise in belief or belonging. The migration check partly supports my reasoning about migration, and the effect is small: immigrants believe and attend more often, but they belong to a denomination less often, so re-weighting to today's immigrant share moves belief by about +1 point and practice by about +0.5, while belonging moves by about -2. The idea that a global trend will pick up the younger generations cannot be tested with these data. The youngest generation in the survey (born since 1980) was the least religious in 2017 (38% believed in God), and the models do not allow for a reversal. The back-cast also shows that earlier waves overestimated belief in 2017, so a rise is the less likely direction here, but a turn in the trend cannot be ruled out from five survey waves.

## Use of AI tools

I used Claude (Anthropic) for guidance on obtaining the data, for writing the Python scripts and for drafting texts. I reviewed the results and edited the texts. I wrote `MY_FORECAST.md` myself and did not change it after committing. [Add here when you wrote it relative to downloading the data and first using the tool; the commit history shows the dates.]

## Sources

- Gedeshi, I., Zulehner, P. M., Rotman, D. et al. (2022). EVS Trend File 1981-2017 (ZA7503; version 3.0.0). GESIS, Cologne. https://doi.org/10.4232/1.14021
- United Nations, Department of Economic and Social Affairs, Population Division. World Population Prospects 2024, medium variant.
