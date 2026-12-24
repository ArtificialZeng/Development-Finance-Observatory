# How much of the 2026 global poverty revision came from India?

[English](README.md) · [简体中文](README.zh-CN.md) · [Index / 索引](../../README.md) · [Python](verify.py) · [Reported output / 日志](reported-output.txt) · [SHA-256](SHA256SUMS)

**India accounted for 96.47% of the net downward revision and 68.93% of all absolute changes** in the reported comparison. The first figure passed our 90% test. The second exceeded the proposed ceiling of 50%, so the joint hypothesis failed.

Both World Bank releases estimate **the same year** at the $3 per person per day line in 2021 purchasing power parity. The change describes a revision to a model estimate. It cannot count people who actually left poverty between March and September.

| Estimated people below the line | March release | September release |
|---|---:|---:|
| World | 826,023,194 | 810,946,777 |
| India, millions | 35.144 | 20.599 |

## How revisions offset one another

The reported world total fell by 15.076 million. Apart from India, 25 economies revised down by a combined 3.544 million and 56 revised up by 3.012 million. Those opposing changes mostly cancel in the global difference. Counting their magnitudes instead brings the total for all 217 common economies to 21.101 million. The September release also adds Greenland.

The unrounded March world rate was already below 10%, despite the rounded display of 10.0%. Neither a first crossing nor a policy effect follows from the two releases.

## Sources and replication

See the [March release](https://blogs.worldbank.org/en/opendata/march-2026-global-poverty-update-from-the-world-bank--new-data-a), the [March 26 correction](https://worldbank.github.io/PIP_data_updates/posts/2026-03-26-pip-data-update/) and the [September update](https://blogs.worldbank.org/en/opendata/september-2026-global-poverty-update-from-the-world-bank--one-in). The [PIP archives](https://api.worldbank.org/pip/v1/versions) identify the versions. Download the [March country file](https://api.worldbank.org/pip/v1/pip?year=2026&povline=3&fill_gaps=true&version=20260324_2021_01_02_PROD&format=csv) and [September country file](https://api.worldbank.org/pip/v1/pip?year=2026&povline=3&fill_gaps=true&version=20260922_2021_01_02_PROD&format=csv). Replace `/pip?` with `/pip-grp?` to obtain the WLD rows.

Keep national rows and Argentina's urban series. Exclude China's extra rural and urban rows. Multiply each rate by the corresponding population. For the net denominator use the difference between published WLD counts. For the gross denominator sum absolute differences on the common set. The [program](verify.py) embeds the aligned rows. Run `python3 verify.py`. The [report excerpt](reported-output.txt) includes checks using common population weights and perturbations of the rates.

All four original files were available for the frozen input. Gemini independently retrieved only part of the country tables and used the supplied transcription. This is an exploratory comparison.

**Source digest mismatch.** The report lists SHA-256 `fa8ffe033d496369337ef40d23ec27ee28223097aa8a23981a555bfc9e6c49ab`. The exported file gives `63021ad7c3f2af54babe11cedb7bff80de80bdabdf6dfd742470f9b69a5b354c`. The input digest matches and the exported script parses. The output is excerpted from Gemini’s report. Independent numerical replication is pending.
