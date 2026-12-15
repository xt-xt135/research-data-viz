# 数据字典（Data Dictionary）

## paper_reported_percentages.csv
论文正文 Fig. 8 / fig. S13 明确报告的单倍型占比。

| 列 | 含义 | 单位/取值 |
|---|---|---|
| metric | 指标名称 | 字符串 |
| percentage | 占比 | %（92.8–98.1）|
| group | 所属基因 | OsMADS2 / OsMADS16 |

来源：Qin et al. 2026 Sci Adv, DOI 10.1126/sciadv.aeh1492。

## mapping_population.csv
论文图位克隆所用群体规模（Materials and Methods）。

| 列 | 含义 |
|---|---|
| population | 群体名称（SSSL / BC1F2 / BC2F2）|
| size | 植株数 |
| role | 用途 |

## nitrogen_levels.csv
论文水培氮水平梯度（Materials and Methods: Hydroponic culture）。

| 列 | 含义 | 单位 |
|---|---|---|
| level | 氮水平（1N/0.6N/0.3N/0.15N）| - |
| (NH4)2SO4_mM | 硫酸铵浓度 | mM |
| KNO3_mM | 硝酸钾浓度 | mM |

## n15_demo.csv
**演示数据（非论文实测）**：¹⁵NO₃⁻ 吸收速率，用于演示作图规范。

| 列 | 含义 |
|---|---|
| genotype | 基因型（WT / OE_OsMADS2 / osmads2）|
| n15_uptake | 演示吸收速率（任意单位）|
| note | 标记 demo |
