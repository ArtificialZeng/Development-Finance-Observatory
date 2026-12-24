# One economy could change the sign of a 120-economy debt balance

[English](README.md) · [简体中文](README.zh-CN.md) · [Index / 索引](../../README.md) · [Python](verify.py) · [Reported output / 日志](reported-output.txt) · [SHA-256](SHA256SUMS)

**Türkiye alone was enough to reverse the sign in two accounting scenarios.** Gemini reported that net transfers on long-term external debt across 120 reporting economies went from a $102.35 billion outflow in 2024 to a $48.58 billion inflow in 2025. All values below are current US dollars.

| 2025 scenario | Net transfer, billions |
|---|---:|
| All 120 observed values | +48.58 |
| Hold Türkiye at its 2024 level | −2.40 |
| Hold Türkiye at its 2023–24 average | −1.01 |

This result concerns the last dollars needed to cross zero. In 2025, 73 economies improved on 2024 and 66 recorded positive transfers. Dropping China changes the comparison substantially. In that 119-economy panel the reported minimum set needed to reverse both signs grows to nine. The result gives no causal estimate of what would have happened without Turkish borrowing.

## What was counted

Net transfers equal loan disbursements less principal and interest payments. The total includes private borrowing without a public guarantee. The study held all other observations fixed and tested all 120 single economies and 7,140 pairs against both baselines. Only Türkiye passed both tests alone. A revision of just over $1.01 billion in the second balance could change the conclusion.

The 2025 sum differs from both the World Bank LMY aggregate (+$48.23 billion) and the [International Debt Report 2026, Figure 1.7](https://thedocs.worldbank.org/en/doc/6e72b0ded996306fa01f5db7a0c38b19-0050052021/related/IDR2026-Ch1.pdf) (+$45.4 billion). The difference from LMY matches the Guyana row. The reason for the remaining discrepancy with the report needs confirmation. This result applies only to the 120-row panel.

## Data and checks

Data from the World Bank’s [International Debt Statistics](https://datacatalog.worldbank.org/search/dataset/0038015/international-debt-statistics), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The program includes a reformatted extract for 2023–25 from [IDS_CSV.zip](https://databank.worldbank.org/data/download/IDS_CSV.zip), using counterpart WLD, a nonempty region in the country metadata and series DT.NTR.DLXF.CD and DT.NTR.DPPG.CD. LMY is kept separately. Save the archive as IDS.zip and use [extract.py](extract.py) to compare vintages. Run `python3 verify.py` with the Python standard library for the frozen test.

The source and input digests matched the Gemini App report. The output is Gemini’s own. Independent replication and comparison with national borrowing and debt-service data are pending.
