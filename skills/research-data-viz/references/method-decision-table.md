# 方法选择决策表（Method Decision Table）

按"数据类型 × 研究问题"选方法。每个选择都要能在报告里写出理由。

## 1. 通用统计方法

| 研究问题 | 数据条件 | 推荐方法 | 注意 |
|---|---|---|---|
| 两组均值比较 | 近似正态、方差齐 | Student t 检验 | 报告效应量(Cohen's d)与 95% CI |
| 两组均值比较 | 非正态/小样本 | Mann-Whitney U | 报告中位数与 IQR |
| 多组均值比较 | 正态、方差齐 | 单因素 ANOVA + 事后(Tukey/Duncan) | 多重比较必须校正 |
| 多组比较 | 方差不齐 | Welch ANOVA + Games-Howell | |
| 两个连续变量关系 | 线性 | Pearson 相关 + 回归 | 报告 r、R²、P、散点图 |
| 两个连续变量关系 | 单调非线/异常值 | Spearman 秩相关 | 相关≠因果 |
| 分类变量关联 | 列联表 | 卡方 / Fisher 精确 | 小样本用 Fisher |
| 预测/归因 | 连续因变量 | 线性/逻辑回归、混合模型 | 检查共线性、残差 |
| 多环境/重复测量 | 层次结构 | 混合模型(lme4/nlme/asreml)、BLUP | 随机效应设定要写清 |
| 高维多重检验 | 大量基因/特征 | BH-FDR 校正 | 只报 P 值不够 |

## 2. 组学分析链

### RNA-seq（有 raw counts）
```
raw reads → fastp(质控/过滤) → HISAT2/STAR(比对) → featureCounts(计数)
→ DESeq2/edgeR(标准化+差异表达, BH-FDR) → clusterProfiler(GO/KEGG)
→ [可选] WGCNA(共表达网络) → Cytoscape(可视化)
```
- DEG 阈值建议：`|log2FC|>1 且 padj<0.05`（若文献用 `FC>1.5 且 P<0.05`，需注明未校正 FDR 的风险）。
- 参考基因组版本（MSU7 / IRGSP-1.0 / 其他）与基因 ID 映射必须记录。

### 表观/结合位点（CUT&Tag / ChIP-seq）
```
FastQC → fastp → 比对(BWA/Rsubread) → MACS2 peak calling(q<0.05, 输入对照)
→ FRiP 质控 → 靶基因注释(基因体± flank) → HOMER de novo motif
```
- 必须记录 effective genome size、peak 判定阈值、是否设输入对照。

### 群体遗传 / 数量性状
- GWAS：TASSEL / GAPIT / rMVP / GEMMA / mrMLM（按群体大小、结构、计算资源选）。
- QTL：双亲群体用 QTL IciMapping / R/qtl；BSA-seq 用 ΔSNP-index。
- 单倍型/系统发育：SNP-Seek 等数据库 → MAF/缺失过滤 → RAxML/IQ-TREE → iTOL。

## 3. 方法选择的"为什么"写法（模板）

> 选用 X 方法，因为数据类型为 [连续/计数/分类]、样本量 [n]、分布特征 [正态/偏态]、研究问题为 [比较/关联/预测]，且 [满足某假设/不满足某假设]。已检查 [前提假设]，并以 [效应量/FDR/敏感性分析] 控制 [多重比较/假阳性] 风险。

## 4. 常见误用

- 用 t 检验比较 3 组以上 → 用 ANOVA。
- 大样本下只看 P 值忽略效应量 → 微小差异也"显著"。
- 相关当因果 → 需实验或因果推断支持。
- 百分比/比例数据直接当正态 → 考虑变换或广义线性模型。
- 多次检验不校正 → FDR 假阳性膨胀。
