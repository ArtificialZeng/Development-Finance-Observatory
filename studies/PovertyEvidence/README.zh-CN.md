# 调查年份与贫困估计

[English](README.md) · [简体中文](README.zh-CN.md) · [发展金融](../../README.zh-CN.md) · [双语清单 CSV](records.csv)

> 这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

- [166 · 描绘 2024 年贫困家庭时，哪些经济体仍用至少五年前的调查？](#r166)
- [212 · 联合国儿童基金会 2025 年报告列出的 89 国住户调查，有多少沿用疫情前的资料？](#r212)

<a id="r166"></a>

## 166 · 描绘 2024 年贫困家庭时，哪些经济体仍用至少五年前的调查？

世界银行一篇工作论文在描绘 2024 年的家庭特征时，对 41 个经济体使用了 2019 年或更早的住户调查。根据世行贫困与不平等平台（PIP）的另一组估计，这些经济体在 2024 年有约 **1.69 亿人**生活在按 2021 年购买力平价计算的每日 3 美元贫困线以下。

论文与 PIP 全国数据能匹配到 153 个经济体，估计有约 7.70 亿人处于极端贫困。上述 41 个经济体占这部分人口的 21.94%。如果从分子和分母中同时去掉早期调查组内贡献最大的坦桑尼亚，占比为 18.53%。论文共覆盖 154 个经济体，阿根廷在本次全国数据中没有对应行。

### 相隔 11 年的两列数据，调查年份可能相同

论文脚注说明，2013 和 2024 两个参照年共用了 19 份调查。Gemini 在附表找到 20 个经济体，两列的调查简称、年份和福利口径完全相同。附表没有列出可区分具体调查文件的编号，无法据此解释差异，也不能断言研究者重复访问了相同家庭。

| 经济体 | 2013 年参照列 | 2024 年参照列 | PDF 页码 |
|---|---|---|---:|
| 阿塞拜疆 | HBS 2005 | HBS 2005 | 47 |
| 博茨瓦纳 | BMTHS 2015 | BMTHS 2015 | 47 |
| 尼加拉瓜 | EMNV 2014 | EMNV 2014 | 48 |
| 乌克兰 | HLCS 2013 | HLCS 2013 | 49 |
| 苏丹 | NBHS 2014 | NBHS 2014 | 49 |

研究者按各参照年的年龄和性别结构调整了人口权重，也调整了收入或消费水平。这些步骤会改变估计的贫困人数，但无法直接观察家庭后来在教育和居住地等方面的变化。表中年份指用于描绘家庭特征的调查时间，不能据此推断贫困总人数沿用了旧数据。

### Sources · 数据定位

- [World Bank Policy Research Working Paper 11489](https://documents1.worldbank.org/curated/en/099727410212633318/pdf/IDU-28e00390-fb84-46d6-8dce-0cb832008346.pdf), October 2026. Footnote 6, PDF p. 7 · Appendix A, pp. 30–33 · Table B5.1, pp. 47–49.
- [PIP national estimates for 2024 · 国别估计](https://api.worldbank.org/pip/v1/pip?country=all&year=2024&povline=3&fill_gaps=true&version=20260922_2021_01_02_PROD&format=csv). September 2026 release, national rows only. The comparison weights economies by PIP estimates. It is not an official survey coverage statistic. 本文按 PIP 国别贫困人口加权，无法由此确定官方调查覆盖率。

---

<a id="r212"></a>

## 212 · 联合国儿童基金会 2025 年报告列出的 89 国住户调查，有多少沿用疫情前的资料？

联合国儿童基金会在《世界儿童状况 2025》中提到，部分住户调查来自新冠疫情前。按附表 A1 列出的调查末年分组，**89 国中有 68 国**落在 2019 年及以前。这类记录在表内七个地区各自都占一半以上，拉丁美洲和加勒比地区列出的 14 国全部在这一组。

跨年调查的分组取决于选用哪一年。柬埔寨的调查横跨 2021 至 2022 年，按起始年和末年统计会落入不同组别。印度只列了 2019 年，单一年份也可能未涵盖所有实地调查阶段。

联合国儿童基金会与救助儿童会整理了这组住户调查，用来比较儿童在教育、健康、住房、营养、环境卫生和饮水方面的生活条件。这里每国只计一次。孟加拉国、菲律宾等儿童人口较多的国家有较新的调查记录。报告还用模型估计调查年份之外的全球和地区趋势。因此，不能将 68 国的占比当成儿童人数占比，也无法据此判断全球趋势估计是否过时。

| Survey years · 表列调查年份 | Countries by last year · 按末年计的国家数 | Countries by first year · 按起始年计的国家数 |
|---|---:|---:|
| 2019 or earlier · 2019 年及以前 | 68 | 72 |
| 2020–2021 | 8 | 5 |
| 2022 or later · 2022 年及以后 | 13 | 12 |

### Sources · 来源

[UNICEF, *The State of the World’s Children 2025*, Table A1 · 附表 A1](https://www.unicef.org/media/176436/file/SOWC-2025-full-report-EN.pdf#page=69) · [Survey sources · 调查来源](https://www.unicef.org/media/176436/file/SOWC-2025-full-report-EN.pdf#page=68) · [Trend estimation · 趋势估计](https://www.unicef.org/media/176436/file/SOWC-2025-full-report-EN.pdf#page=73)
