# 一个经济体就能改变 120 个经济体外债净转移总额的正负号

[English](README.md) · [简体中文](README.zh-CN.md) · [Index / 索引](../../README.zh-CN.md) · [Python](verify.py) · [Reported output / 日志](reported-output.txt) · [SHA-256](SHA256SUMS)

**两种反事实记账中，只固定土耳其一国的数值，总额就从净流入变为净流出。** Gemini 报告，120 个经济体的长期外债净转移从 2024 年净流出 1023.5 亿美元变为 2025 年净流入 485.8 亿美元。

| 2025 年情景 | 净转移（十亿美元） |
|---|---:|
| 120 个经济体实际值 | +48.58 |
| 土耳其维持 2024 年数值 | −2.40 |
| 土耳其维持 2023 至 2024 年均值 | −1.01 |

这个检验衡量跨过零点所需的边际金额。2025 年有 73 个经济体较上年改善，66 个为净流入。剔除中国后，报告中让两种情景同时转为非正所需的最小集合增至九个经济体。这个检验不能推断土耳其借款的因果作用。

## 统计口径

净转移是提款减去还本付息，含未获公共担保的私人借款。固定其他数值，分别对 120 个单独经济体和 7140 个两两组合检验两种基准。仅土耳其单独通过。第二种余额若上修略多于 10.1 亿美元，结论就可能改变。

2025 年样本合计与世行 LMY 汇总行（净流入 482.3 亿美元）、[《国际债务报告 2026》图 1.7](https://thedocs.worldbank.org/en/doc/6e72b0ded996306fa01f5db7a0c38b19-0050052021/related/IDR2026-Ch1.pdf)（净流入 454 亿美元）不同。前一差额与圭亚那一行相符，后一口径差异仍待解释。结论仅限 120 个经济体。

## 数据与核验

数据来自世界银行[国际债务统计](https://datacatalog.worldbank.org/search/dataset/0038015/international-debt-statistics)，依据 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 重新整理。程序内含 2023 至 2025 年转录。把[公开压缩包](https://databank.worldbank.org/data/download/IDS_CSV.zip)保存为 IDS.zip，用 [extract.py](extract.py) 对比版本。筛选交易对手 WLD、地区字段非空的经济体，取 DT.NTR.DLXF.CD 和 DT.NTR.DPPG.CD 两项，LMY 单列。执行 `python3 verify.py` 仅需 Python 标准库。

输入与源码摘要均匹配 Gemini App 报告。日志来自 Gemini，尚待独立复算及各国提款和还本付息数据外验。
