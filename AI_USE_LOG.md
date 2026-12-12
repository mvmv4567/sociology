# AI-use log: Religion in Europe, 2036 (Denmark)

This log covers one long conversation. My messages were written in Ukrainian and are given here in English translation, in the order sent.

## 1. Tool, tier and date

| Item | Entry |
|---|---|
| Tool | Claude (Anthropic), claude.ai chat interface |
| Model | Claude Sonnet 5.5 (as stated by the app) |
| Tier | Free |
| Dates | 26 November 2026 to 11 December 2026 (first version submitted on 1 December 2026; later sessions followed the feedback) |
| First commit of `MY_FORECAST.md` | On 26 November 2026 the GitHub file list in my screenshot (uploaded at about 10:24 UTC) shows `MY_FORECAST.md` created 12 minutes earlier, about 10:12 UTC, and my first output table from the scripts was uploaded at about 10:23 UTC. This shows the order of events on GitHub and in this chat; it does not by itself prove what I had seen elsewhere. The hash and exact time are in `git log --reverse` and are not recorded here. |
| Who ran the code | I ran my first versions of `religion_dk.py` and `forecast_dk.py` locally in PowerShell (prompts 25 to 29 and 40 to 41). Later versions and `migration_check.py` were run by Claude in its own environment on the data file I uploaded; the result files in the repository come from those runs. |
| Tools used inside the chat | Web search and file reading, which Claude ran itself |

**What the AI was used for.** Finding the right dataset and filling in the GESIS access forms; explaining git and PowerShell steps; writing three Python scripts (`religion_dk.py`, `forecast_dk.py`, `migration_check.py`); drafting `README.md`, `SCENARIO_2036.md`, `.gitignore`, `requirements.txt` and this log; reviewing the method.

**Order of events.** I wrote `MY_FORECAST.md` myself and committed it as my first commit; the GitHub file list in my screenshot shows it created about 12 minutes before I uploaded the first output of the scripts (details in the table above). Before that, the chat covered how to get the data and a structural check of the downloaded file (respondents per wave and which variables exist); no percentages for believing, belonging or practice had been shown. I sent the text of my forecast to the AI only later, to have it formatted for the README. Prompt 50 asked whether I may see the data before forecasting, and prompts 58 and 59 ('I just wrote it to you only now') mean that I sent the AI the text then; the text itself had been written and committed earlier, which the commit date above shows. The AI advised against editing `MY_FORECAST.md`, and the file was not edited.

## 2. Prompts (English translation of my messages)

"Excerpt" means I attached a short excerpt of Claude's own previous reply to ask about it. Messages that only pasted text or attached a file are described in brackets.

1. [Assignment text pasted in full.] I need to do the assignment, I want to collect data on Denmark from the GESIS site for it.
2. [Attached ZA7503_cdb.pdf.] Is this the one or not?
3. I don't understand what to download, I understood the format, but what should it be called.
4. Okay, either give me a link for this or explain how and what to search for on the WVS site.
5. [Pasted the GESIS study page text.] Here, there is also this on the GESIS page.
6. [GESIS form fields: Study title, Study number, Persistent Identifier/DOI, Where applicable specific variables.] I need to fill in this thing for GESIS, give the answer.
7. [The list of variables suggested by Claude: S002EVS, S003, S020, X002, X003, F050, F063, F034, F025, F028.] For this, filled in please.
8. [Pasted form fields: Title of research project; Start date; End date; Description of research goal; Description of methodological approach. No other text.]
9. [Pasted GESIS contract sections 2 to 4.] I don't understand what they want from me here.
10. [Pasted contract section 5, "Data security concept". No other text.]
11. [Pasted contract section 10, "Contract amendments", and the signature block. No other text.]
12. I don't understand how to give my signature.
13. Can it be sent to them online? And I need the data quickly, maybe WVSA will be easier.
14. I can't find the data [file] for download on the page.
15. [Screenshot of the GESIS study page. No text.]
16. [Attached ZA7503_EVS_WVS_Merge_Syntax_stata.do, ZA7503_EVS_WVS_Merge_Syntax_SPSS.sps, ZA7503_v3-0-0.dta, ZA7503_v3-0-0_missing.do, ZA7503_v3-0-0.sav.] Here is the data, tell me whether everything opens and whether the data meet the assignment requirement (at least three survey waves).
17. [Excerpt: reminder to commit MY_FORECAST.md first.] I don't understand what you want, what to add where.
18. [Excerpt: "create an empty project folder and make it a repository".] How is that done.
19. I made the file, what next.
20. [Excerpt: add a .gitignore file.] Give me this file or help me make it.
21. [Excerpt: choose Python or R.] I have PyCharm, PowerShell, make me this file.
22. [Excerpt: "put the script in the repository folder".] What is a script, I don't know at all what to do, so give instructions right away and attach what to paste.
23. [Excerpt: the cd and python commands.] I don't even know how to replace the paths.
24. [Excerpt: open PowerShell from the address bar.] God, I have all these files in Downloads, is there another way, because I typed in the folder on my laptop and Microsoft search opened in Outlook.
25. [Screenshot of PowerShell after the command.] I did everything, nothing ran.
26. [Screenshot of the PermissionError.] Is everything okay?
27. [Screenshot of `dir *.dta`. No text.]
28. [Screenshot of `dir` inside the data folder. No text.]
29. [Screenshot of the first script's output table. No text.]
30. [Excerpt: "then commit ... do not add the .dta file".] I did not understand this part of the sentence.
31. [Screenshot of the GitHub file list.] Do I have everything I need?
32. [Excerpt: the definitions of indicators.] Please elaborate, you presented everything very vaguely. I have not read the files; tell me which indicators there are, describe the content of the file in general, and also what you will compare and by which methods.
33. [Excerpt: "find or ask me for the population document".] Either find the document or give me a link so I can upload it for you. [Pasted text of "Problem 2: the sharp break in 2017. Between 2008 and 2017 the indicators fall much more sharply than in earlier periods (for example belief in God from 0.629 to 0.508). This may be a real change, or a result of the change in survey method and sample size in 2017 (3,362 against 1,507). This will strongly affect all forecasts, so it must be discussed in the report, not passed over."] This will have to be highlighted, according to the standards.
34. [Excerpt: the DST links.] The links do not open.
35. Nothing opens.
36. [Screenshot of the UN population pyramid for Denmark 2036.] Is it suitable or not.
37. [Attached Denmark-2036.xlsx.] Here, you will cite in the paper that this is the UN.
38. Do it.
39. [Excerpt: "put forecast_dk.py in Downloads".] Is this on git or just download.
40. [Screenshot of PowerShell while the forecast script ran. No text.]
41. [Screenshot of the Downloads folder with result files.] Is that all?
42. [Excerpt: "do not add the .dta file".] Which one is that.
43. Done, what next.
44. [Excerpt: practice estimate depends on ageing.] Can this be resolved somehow, a check with other methods, more extensive data.
45. [Excerpt: "1. Check in the existing data".] Explain again what you mean.
46. [Excerpt: "use S2 and S3 for the centre, S1 as upper bound".] Go ahead.
47. Okay, what remains to be done for the project, what will the final result look like, and what still needs work? Please analyse all the data you have, your methodological assessments and conclusions, calculations.
48. [Excerpt: the results table.] What does "centre" mean here.
49. Write the README.
50. My prediction must be based only on my opinion, I must not see the data?
51. Did we take data on Christianity or on all religions and denominations?
52. Okay, this needs to be changed and stated. Another question about migration policy in Denmark in general.
53. [Excerpt: "what exactly interests you about migration".] I would like to go into this a little, yes, how best to collect data, and we still need to take as the basis the data we took from that site.
54. [Excerpt: option B, the DST projection table.] Give a link for this, but I would still like to base the research on the original data.
55. Nothing opens again, what other options are there.
56. Okay, it does not open for me, maybe you can find some current data for this.
57. Did you change this in the code? What should I do?
58. Regarding my forecast, in my opinion belief in God has increased, as has the share belonging to a denomination, practice at the same level. This is connected with people's reaction to crises and with migration. Although, regardless of the data, judging only by the information I have, the Danish population is not very devout (believes in God, belongs to denominations), but I think this trend may change later, even if in the young generation (millennials, Gen Z, Alpha) we do not see a religious inclination in Denmark, maybe a global trend will pick them up. This is my forecast, format it nicely but do not change the substance, and add it to the README.
59. This is my initial forecast, I just wrote it to you only now, so add it to my forecast.
60. So, what should the result on git look like, after running.
61. Does the order in which I upload the other files matter?
62. create an ai log of this chat AI-use log (required), with four elements: tool, tier and date; your exact prompts, verbatim (you can translate into English); what you did with the AI's output, and why; at least one claim checked against a named source.
63. [Excerpt: the list of things to confirm in the log.] You were not asked to do this, so remove it; I sent the forecast and made it in advance (keep only the English translation, the Ukrainian original is not needed).
64. [Screenshot of a rubric with "Strong work" and "Weak work" lists.] What of this do we have.
65. What is the range and the spread in this context.
66. Did we apply weighting or not?
67. [Pasted the instructor's feedback on the assignment: 14/20 with deductions for the missing scenario file, inconsistent numbers, the back-test wording, no theory, file names and unfilled templates.] Here is the assessment of the work, process it, maybe the grade is underestimated, assess please.
68. [Pasted a second round of feedback on the revised repository: unfilled template in the log, duplicated file names, back-cast correction compared with a mixed-mode 2017, inconsistent exclusion of scenario S1, unequal scenario weights, headline versus corrected centre, effect of generational replacement, wording of verdicts, numbers without tables, an unchecked reference, and misleading column names.] Here is the feedback on the latest version, process it and fix it.
69. [Pasted a third round of feedback, with three numbered points of my own: fill in the template fields and the first-commit hash, check that MY_FORECAST.md is in the repository, add this round to the log. The feedback itself covered: no external check of membership against the church register; the back-cast correction counting the 2017 shock twice, covering 9 years against a 19-year forecast and ending below the lowest scenario; the scenario headline disagreeing with the README; the central estimate coinciding with the replacement-only figure by chance; the 2017 interview mode treated only as an unjustified 50/50 sensitivity; only two back-casts and a range that is not a probability interval; survey weights; a rounding difference (6.2% against 6.15%); unpinned requirements and a minimal .gitignore.] Process and fix it.
70. Continue.
71. Continue.
72. [Excerpt: "1. Tier ... 2. First commit of MY_FORECAST.md".] About the type of Claude, it is not necessary, it seems, but it was free; it was sent on 1 December.
73. [Pasted a fourth round of feedback and my own numbered to-do list: the table says about 75% for belonging while the text says it is probably too high and the register leads to about 63%, so add a register-extrapolation row or column; the statement that the register points to the lower end of the range is wrong because 63% (about 66% with other denominations) is below even the lowest bound of 67%; one dummy for web and postal averages two modes that act in opposite directions, so split it into two; the scenario ranges now use only the dummy variant, so the unadjusted 72% for belonging lies outside "73 to 78%"; 47% in the results against 46% in Methods; step 1 uses six cohorts while the forecast uses eight and the README describes only one; the scenario table and terms are too dense for a general reader; no Danish context in the theory (cultural Christianity, Zuckerman); fill in tier and hash, add prompt 71, check MY_FORECAST.md in the repository, fix points 1, 2 and 5, and optionally split the dummy and add Danish context.] Fix everything, add the prompts to the AI log and all the rest.
74. Why did we choose Kyiv specifically.
75. [Pasted a fifth round of feedback: no commit hash and a log statement stronger than the evidence; the log says I ran the scripts although the last session advised me to run them myself; MY_FORECAST.md missing from the archive; an unsourced sentence about immigrants and the church; software versions written by the AI; the log date out of date and this round missing; "pinned" overstated; the scenario too long, its headline inconsistent and the age-effect scenario gone; the register comparison crude; the back-cast not testing the dummy model; the headline using the model average although three lines of evidence point lower; check that Zuckerman (2008) and Norris and Inglehart (2004) exist with these details.]
76. Continue.
77. Continue.
78. Continue.
79. [Attached README, scenario and archive from another version of the work, and pasted a comparison of the two: the other README corrects a sentence about composition that the register does not show; its sentence about the church is more cautious; my order-of-events wording was stronger than the evidence; its scenario wording is more careful ("rarely", "may").] Where is mine better? Analyse these points and transfer them if they are apt.

## 3. What I did with the AI's output, and why

| AI output | What I did | Why |
|---|---|---|
| Identified the EVS Trend File 1981-2017 (ZA7503) and the variable names | Downloaded the file from GESIS and used the variables in the codebook I uploaded | The assignment needs a country with at least three waves; Denmark has five |
| Texts for the GESIS access forms; a warning that the contract might be the wrong form | Used the wording for the form fields; downloaded the data through the catalogue page | The study description says this file can be downloaded directly |
| Structural check of the data file | Used it to confirm the file opens and Denmark has five waves | Requirement "at least three waves" |
| Reminder to write `MY_FORECAST.md` first and not edit it | Wrote and committed the file first (GitHub shows it created about 12 minutes before I uploaded the first script output); did not add my later text to it | The assignment forbids editing it, and a later edit would misrepresent when it was written |
| Python scripts `religion_dk.py`, `forecast_dk.py`, `migration_check.py` | Ran the first versions myself in PowerShell; the later versions were run by Claude in its own environment on my data file, and I uploaded scripts and result files to GitHub | I cannot write this code myself; I ran it to get results from the original data |
| Indicator definitions (belief in God, any denomination, monthly attendance) and 10-year cohorts | Used as proposed | The thresholds are method choices that I justify in the README |
| Choice to report practice from scenarios S2 and S3, with S1 as an upper bound | Used as proposed | Back-cast errors and the within-cohort check disagreed, so both are shown |
| UN population table for 2036 | Downloaded it from a population-pyramid page and cite it as United Nations, World Population Prospects 2024, medium variant | Statistics Denmark pages would not open for me |
| Drafts of `SCENARIO_2036.md`, `README.md` and this log | Used as drafts for the repository; the numbers come from the CSV files produced by the scripts | The text has to match the results |
| Formatting of my forecast text for the README | Added to the README as my initial forecast, compared with the results | The README comparison reflects what I committed in advance |
| AI check of the rubric and of the instructor's feedback against my repository | Revised the scripts and texts, re-ran the scripts and uploaded the corrected files, including the scenario, requirements and cohort-ageing files that were missing | The feedback showed missing files and numbers that disagreed between README, CSV and chart |
| Second round of feedback (prompt 68) | Checked each point against my files; changed the headline rule (the scenario with the largest back-cast error is left out for every indicator, the others weighted equally), compared the back-cast with face-to-face 2017 respondents, added the replacement-only calculation, renamed the summary columns, re-ran the scripts and rebuilt the files | The points were correct when checked against the data |
| Third round of feedback (prompts 69 and 70) | Checked each point; added the church-register check with sourced figures, estimated the 2017 interview mode inside the model (mode dummy) instead of averaging two treatments, relabelled the downside column as a judgement and the ranges as not probability intervals, added weight sensitivity, corrected the replacement wording, added lower version bounds to `requirements.txt`, extended `.gitignore`, re-ran the scripts and rebuilt the files | The points were correct when checked against the data and sources; the register figures show my belonging estimate is probably too high |
| Fourth round of feedback (prompts 71 to 73) | Checked each point against the data; added the register extrapolation to the results table and corrected the wording (it lies at or below the lowest scenario result, not at the lower end of the range); split the mode dummy into web and postal; made the ranges cover all three treatments of 2017; made step 1 use the same eight cohorts as the forecast; made the scenario plainer with a four-column table; added the Danish context (cultural religion, register composition); re-ran all scripts and rebuilt the files | The points were correct when checked against the data; the mode dummies act in opposite directions (postal 62.7% belief, web 50.4%) |
| Fifth round of feedback (prompts 75 to 78) | Rewrote the first-commit and who-ran-the-code rows to say only what the evidence shows; added the source for the church statement and softened it to the page's own wording; replaced the version line with the versions in my PowerShell output; shortened the scenario and made its headline a judgement range that matches the README; added caveats on the register comparison and on what the back-casts do not test | The points were correct; the church statement turned out to be on the page, but was not sourced in the log |
| Comparison with another version of the work (prompt 79) | Compared the README, scenario, log and every file of the archive; kept my sourced sentence about the church and added the cautious part of the other one (not separated from exits and deaths); corrected the overstated composition sentence; changed "do not take it up" to "rarely" and the headline verbs to "may"; softened the order-of-events wording to what the timestamps show | The comparison was right on four points; the scripts and all result tables were identical in both versions |
| New script output (`supporting_numbers.csv`, `backcast_chart.png`, headline columns) | Used so that every figure in the texts has a table or chart behind it | Rubric: do not state a conclusion that is not in a table |
| Theory paragraph (generational replacement, fuzzy fidelity, existential security) | Used as interpretation, with sources checked as listed below | Feedback asked for the forecast to be explained through theory |

## 4. Claims checked against named sources

| Claim | Source checked | Result |
|---|---|---|
| Denmark has five EVS waves with 1,182, 1,030, 1,023, 1,507 and 3,362 respondents | `ZA7503_v3-0-0.dta` opened with pandas; my own PowerShell run printed the same table | Confirmed |
| Value codes: F025 0 = no denomination, 1 to 9 = denominations; Danish 2017 sample is 78.1% Protestant and 18.5% none | EVS Trend File 1981-2017 variable report (ZA7503_cdb.pdf, p. 476) and the data file | Confirmed; so the indicators cover all religions, not only Christianity |
| Denmark used mixed modes in 2017 | Variable `mode` in the data (1,696 face to face, 1,255 web, 411 postal) and the ZA7503 codebook | Confirmed |
| AI claim that the 2017 fall might be due to the change of mode | Same data: face-to-face respondents alone show 49% belief in 2017 against 63% in 2008 | Partly wrong: the fall also appears among face-to-face respondents, so mode does not explain it alone |
| AI claim that S2 and S3 give about 5 to 7.5% for monthly practice | `forecast_2036_all.csv` (S2 7.5 to 9.1%, S3 5.0 to 6.3%) | Wrong; corrected by the AI in the chat |
| AI claim that the age effect on practice appears only in the 1940-49 cohort | `cohort_aging_check.csv` (rises in all cohorts except the oldest) | Wrong; corrected by the AI in the chat |
| The UN file matches the pyramid shown on the population-pyramid page | Sum of `Denmark-2036.xlsx` is 6,124,297; the page shows 6,124,307 | Confirmed within rounding |
| README said models only barely beat "no change" for belief | `backcast_summary.csv`: in 2008 two of three models were worse (+8.8 and +7.4 against +6.0), in 2017 all three marginally better | Imprecise; README corrected |
| README said S1 did worst in the practice back-cast | `backcast_summary.csv`: S1 worst in 2008 (+3.24) but S3 worst in 2017 (+2.65 against +2.19) | Wrong; corrected to "beaten by S2 in both back-casts" |
| README said belief and belonging differ mostly between cohorts, not within them | `cohort_aging_check.csv`: belief rose within the 1950s and 1960s cohorts by about 5 points per decade; belonging fell within all cohorts | Wrong for belief; corrected |
| Voas (2009) finds each generation less religious than the last and describes fuzzy fidelity | Essex repository record for European Sociological Review 25(2), 155-168, DOI 10.1093/esr/jcn044, and its abstract | Confirmed |
| Storm (2009) names "belonging without believing" as a type of fuzzy fidelity | Research portal record, Journal for the Scientific Study of Religion 48(4), 702-718, and its abstract | Confirmed |
| Reviewer: against face-to-face 2017 respondents the back-cast bias for belonging and practice almost disappears (S2: +0.3 and +0.1 points), but grows for belief | `backcast.csv`, column `actual_capi` | Confirmed (S2: +0.31, +0.08; belief S2 +12.5) |
| Reviewer: S1 had the largest back-cast error for belonging in both back-casts | `backcast_summary.csv` (+3.93 and +4.26 points) | Confirmed; S1 also has the largest mean error for belief and practice, so the same rule now applies to all |
| Reviewer: replacement alone lowers belief from 50.8% to about 46% | `supporting_numbers.csv`, rows `replacement_only_*` (50.85 and 46.16) | Confirmed; text corrected, which had said "only slightly" |
| Reviewer: equal scenario weights change the centre | `forecast_2036_summary.csv` (rows pooled four, four and two) | Confirmed; the central value is now the mean of the scenario means |
| Weights range 0.07 to 5.08 in 2017; at most about 7% attend monthly in cohorts born after 1959 | `supporting_numbers.csv` (`weight_S017_*`, `practice_monthly_highest_cell_pct` = 6.75) | Confirmed; now in a table |
| Voas and Doebler (2011) analyse EVS waves 1990, 1999 and 2008 and conclude that societies change religiously mainly through replacement of older by younger people | Abstract in the Essex repository and the RASCEE journal page, Religion and Society in Central and Eastern Europe 4(1), 39-62 | Confirmed |
| README: the church names immigrants and descendants not becoming members as one of the primary reasons for the fall | Folkekirken.dk, Medlemmer, https://www.folkekirken.dk/om-folkekirken/statistik-om-folkekirken/medlemmer (read again on 11 December 2026) | Confirmed; wording softened to "one of the primary reasons", and my data show the pattern but not the cause |
| Zuckerman (2008) exists as New York: New York University Press, Society without God: What the Least Religious Nations Can Tell Us About Contentment | Library catalogue record (University of Southern Indiana) and Publishers Weekly listing | Confirmed |
| Norris and Inglehart (2004) exists as Sacred and Secular: Religion and Politics Worldwide, Cambridge University Press | Cambridge University Press and Harvard Kennedy School publication pages, and a library catalogue record (Texas A&M) | Confirmed |
| Versions of Python and packages | My PowerShell output of 26 November 2026: Python 3.14.7, pandas 3.0.6, numpy 2.5.3, and matplotlib 3.11.2 installed that day | Taken from the output; the sandbox that ran the later versions may have used other versions |
| Reviewer: postal and web interviews differ in opposite directions in 2017 | `supporting_numbers.csv`: belief 62.7% postal against 50.4% web, monthly attendance 10.1% against 4.0% | Confirmed; one dummy replaced by two |
| Reviewer: the unadjusted belonging result (72%) lay outside the range 73 to 78% | `forecast_2036_summary.csv`, column `basis_mean_all2017` (71.9%) | Confirmed; ranges now cover all three treatments (69 to 78%) |
| Reviewer: 47% in the results, 46% in Methods | `forecast_2036_summary.csv`, `h_central` for belief | Confirmed (46.6%); the text now uses 47% or the exact range 46.4 to 46.6% |
| Reviewer: step 1 uses six cohorts, the forecast eight | `religion_dk.py` against `forecast_dk.py` | Confirmed; both now use the same eight cohorts, and 12 of 174 cells have fewer than 30 respondents |
| Register-based figure comparable with my belonging definition | `supporting_numbers.csv`, topic `register_check`: 63.4% extrapolated, plus 3.45% other denominations gives 66.9%, plus the 2.2-point gap to EVS gives 69.1% | At or just below the lowest scenario result (69%), well below the central 75% |
| Zuckerman (2008): most Danes and Swedes "belong without believing", chapter 8 on cultural religion, explanations include a state-subsidised church monopoly and a secure society | Excerpt of the book on Project MUSE (chapter text and table of contents) and the Publishers Weekly summary | Confirmed in the excerpts and summary I could read; I did not read the whole book |
| Reviewer: the register shows 4,205,884 members in the fourth quarter of 2026 | Folkekirken.dk and Statistics Denmark releases | Not found; the figure I could verify is 4,217,476 members, 70.0% of 6,025,603 inhabitants on 1 January 2026 |
| Share of the population in the Church of Denmark on 1 January 2017 | Statistics Denmark, Nyt of 24 February 2017 (https://www.dst.dk/nyt/22780) | 75.9%, one point lower than a year earlier; 85.9% among persons of Danish origin |
| EVS 2017 belonging is consistent with the register | EVS Protestant share 78.1% of adults against 75.9% of the whole population | Agree to within about two points; different populations, so not exact |
| Register pace against my models | 75.9% (2017) to 70.0% (2026) is 0.66 points a year; my belonging figure falls 0.33 a year (81.5% to 75.3% over 19 years) | My models fall half as fast; belonging is probably overestimated |
| Reviewer: replacement-only attendance is 6.15%, not 6.2% | `supporting_numbers.csv` (6.15) | Confirmed; README now says 6.15% |
| Reviewer: weights matter | `supporting_numbers.csv`: 2017 unweighted shares 55.2%, 83.2%, 9.4% against weighted 50.8%, 81.5%, 6.5%; capping weights at 3 changes them by less than 0.2 points | Confirmed: weighting itself matters, extreme weights do not |
| Immigrants and descendants were 16.8% of the Danish population on 1 January 2026; immigrants born abroad were 14.8% of adults | Statistics Denmark, subject page on immigrants and descendants (updated 12.02.2026) and Statistics Denmark Nyt of 26 February 2026 (6.1% plus 8.7%) | Confirmed from the pages as read in the chat |

## 5. Claims not checked independently

- That Denmark took part in 8 of the first 10 rounds of the European Social Survey (from the ESS participating-countries document found by search); only mentioned as an optional extension.
- Zuckerman (2008): the bibliographic details were confirmed, but the content only through excerpts and reviews, not the whole book. The theory section is an interpretation consistent with my results, not a test of the theories.
- Table names and contents at Statistics Denmark (FRDK126, FRDK526, IEPCT, KMSTA001) were taken from their listings; I could not open the tables.
