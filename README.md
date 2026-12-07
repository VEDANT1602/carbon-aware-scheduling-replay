# What an hour of scheduling flexibility bought at ARCHER2

Across eight weeks and 292,776 observed allocations, the four-week historical signal saved a modeled 204.23 kg CO₂, or 0.0313% of all-job compute emissions. The simpler previous-day signal saved 116.09 kg under the same rules.

| Scheduling rule | Modeled saving (kg CO₂) |
| --- | ---: |
| Previous day, protected schedule | 116.09 |
| Same weekdays in the previous four weeks, protected schedule | 204.23 |
| Feasible schedule using future carbon measurements | 1,001.99 |
| Capacity-relaxed upper bound | 1,017.09 |

The trace gives start times. Submission times and permission to delay a particular job are unknown. The replay offers jobs of up to four nodes delays of 0, 30 or 60 minutes and protects the other jobs' start times. Its carbon estimates use national-average intensity and a power assumption. Allowing a different fixed power for each job within the central half of the March meter distribution gave 101–289 kg for the four-week rule. [Weekly results](study/outputs/seasonal.csv) · [Power sensitivity by week](study/outputs/power_sensitivity.csv)

Run `python study/scripts/summarize_seasonal.py` to pool the checked-in weekly results offline. It counts each allocation once per policy and divides summed savings by the all-job baseline. To replay the scheduling decisions from the ARCHER2 inputs, use the [seasonal reproduction instructions](study/README.md). The older root-level script uses an ELB request trace.

Scheduling study by Vedant Thaker. [Edition history](study/PREPARATION.md) · [Technical-report catalog](https://github.com/VEDANT1602/research-library/blob/main/CATALOG.md)

[Paper (PDF)](manuscript.pdf) · [Editable text](manuscript.md) · [Methods and study files](study/README.md) · [Manuscript history](study/VERSION.md)

[Author-owned software license](LICENSE) · [Third-party terms](LICENSING.md) · [Previous version](https://github.com/VEDANT1602/carbon-aware-scheduling-replay/tree/e5b3039b2c8aba1695f08a9bef441d31d65950c0)
