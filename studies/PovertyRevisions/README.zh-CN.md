# 全球极贫人数预测下调，印度占多少？

[English](README.md) · [简体中文](README.zh-CN.md) · [Index / 索引](../../README.zh-CN.md) · [Python](verify.py) · [Reported output / 日志](reported-output.txt) · [SHA-256](SHA256SUMS)

**据交付报告，印度占净下调的 96.47%，占各经济体绝对修订总额的 68.93%。** 第一项超过预设的九成门槛，第二项超过了预设的五成上限，因此联合假说未通过。

世行两次发布都预测 **2026 年**，采用按 2021 年购买力平价计的每人每日 3 美元线。前后变化反映模型估计的修订，无法据此计算三月至九月实际脱贫人数。

| 预计低于贫困线的人数 | 三月版 | 九月版 |
|---|---:|---:|
| 全球 | 826,023,194 | 810,946,777 |
| 印度，万人 | 3,514.4 | 2,059.9 |

## 为什么两个比例不同？

全球合计下调约 1,507.6 万。除印度外，25 个经济体合计下调约 354.4 万，56 个经济体合计上调约 301.2 万，大部分相互抵消。若把各方向的变动按绝对值累加，两版共有的 217 个经济体合计约 2,110.1 万。九月版另增加格陵兰。

三月的全球比例显示为 10.0%，未舍入值已经低于 10%。两版对照不能证明首次跌破一成，也不能归因于特定政策。

## 来源与复现

参见[三月发布](https://blogs.worldbank.org/en/opendata/march-2026-global-poverty-update-from-the-world-bank--new-data-a)、[三月更正](https://worldbank.github.io/PIP_data_updates/posts/2026-03-26-pip-data-update/)和[九月更新](https://blogs.worldbank.org/en/opendata/september-2026-global-poverty-update-from-the-world-bank--one-in)。从[世行版本库](https://api.worldbank.org/pip/v1/versions)核实版本，下载[三月国别表](https://api.worldbank.org/pip/v1/pip?year=2026&povline=3&fill_gaps=true&version=20260324_2021_01_02_PROD&format=csv)和[九月国别表](https://api.worldbank.org/pip/v1/pip?year=2026&povline=3&fill_gaps=true&version=20260922_2021_01_02_PROD&format=csv)。把网址中 `/pip?` 改为 `/pip-grp?` 可取全球 WLD 行。

保留全国行和阿根廷唯一的城市行，排除中国额外的城乡行。各经济体用当版人口乘贫困率。净额分母用两版官方全球人数之差，绝对额分母只用共有经济体。[程序](verify.py)已内嵌转录数据，运行 `python3 verify.py`。[报告摘录](reported-output.txt)包含统一人口权重及扰动测试。

冻结输入时已取得四份原表，Gemini 自行重取时只取得部分国别数据，实际使用给定转录。这是一项探索性对照。

**源码摘要未匹配。** 报告所列 SHA-256 为 `fa8ffe033d496369337ef40d23ec27ee28223097aa8a23981a555bfc9e6c49ab`，导出的程序为 `63021ad7c3f2af54babe11cedb7bff80de80bdabdf6dfd742470f9b69a5b354c`。原始输入摘要吻合，程序已通过语法检查。日志摘自 Gemini 报告，数值未独立复算。
