# 水稻 NUE 分析：五环节详细流程

本文件给出每个环节的操作细节、NUE 指标定义与公式、常用命令线索。文献与 Protocol 的完整清单见 `protocols-and-literature.md`，软件官方文档见 `software-and-tools.md`。

## 环节 A：表型与 NUE 指标计算

### 常用 NUE 指标定义

| 指标 | 含义 | 常用公式 |
|---|---|---|
| AE（农学效率） | 单位施氮增产量 | (Y_N − Y_0) / F |
| PE（生理效率） | 单位氮吸收增量产出的产量 | (Y_N − Y_0) / (N_N − N_0) |
| RE（回收效率） | 肥料氮被吸收的比例 | (N_N − N_0) / F |
| PFP（偏生产力） | 单位施氮量的产量 | Y_N / F |
| NUEg | 籽粒产量 / 植株总氮 | YR / TN |
| NUEb | 干物质 / 植株总氮 | TD / TN |
| NPE | 氮生理效率 | Δ(YR−Y0) / Δ(TN−TN0) |

其中 Y_N 为施氮产量、Y_0 为不施氮产量、F 为施氮量、N_N/N_0 为对应植株总氮、TN 为植株总氮、TD 为总干物质。

注意：NUE 量化方式不同会得到显著不同的估计值。必读方法学文献：
Coggins S, McDonald AJ, Silva JV, et al. Data-driven strategies to improve nitrogen use efficiency of rice farming in South Asia. **Nature Sustainability** 2025;8:22–33. DOI: 10.1038/s41893-024-01496-3
Coggins 等另有一文专门比较 NUEdiff / NUE15N / NUEbala 三种口径：**Nature Sustainability** 2021. DOI: 10.1038/s43016-021-00263-3

### 操作步骤

1. 统一材料 ID，表型数据用长格式（long-format），记录基因型、氮水平、地点、年份、重复。
2. 用 `scripts/nue_metrics.py` 计算各指标；检查异常值、正态性。
3. 多环境/多年数据做 BLUP：R `lme4::lmer` 或 `asreml`，模型含 genotype + N + genotype×N + environment。
4. 表型协议参考：Chen A, et al. Plant Physiological Data and Nitrogen Utilization（Bio-protocol，SPAD、烘干、消解与 NUEg/NUEb/NPE 计算）；Sharma N, et al. **Front Plant Sci** 2018;9:1452（PMID 30327662）；Madan B, Raghuram N. **Plants** 2024;13(18):2567（PMID 39339542）。

## 环节 B：基因型 QC 与群体结构

### PLINK 1.9 典型流程

```bash
# 过滤：MAF 0.05、个体缺失率 0.1、SNP 缺失率 0.1
plink --bfile input --maf 0.05 --geno 0.1 --mind 0.1 --make-bed --out qc
# PCA
plink --bfile qc --pca 10 --out pca
# LD 剪枝（用于 kinship / structure）
plink --bfile qc --indep-pairwise 50 5 0.2 --out ld
plink --bfile qc --extract ld.prune.in --make-bed --out pruned
# kinship / IBS
plink --bfile qc --make-rel square --out kinship
```

- 保留 Chr01–Chr12，剔除未挂载 scaffold。
- 水稻变异资源：SNP-Seek（3K RGP，snp-seek.irri.org）；Rice Genome Annotation Project（rice.uga.edu）。

## 环节 C：遗传定位

### 按群体类型选工具

| 群体类型 | 首选工具 | 说明 |
|---|---|---|
| 自然群体 / 多样性面板 | TASSEL 5、GAPIT 3/4、rMVP | MLM(Q+K)、CMLM、FarmCPU；控制群体结构与亲缘 |
| 大样本自然群体 | GEMMA / EMMAX | 混合模型，P3D 加速 |
| 多位点 / QTN×环境 | mrMLM、3VmrMLM、Fast3VmrMLM | 多位点 GWAS，阈值较宽松 |
| 双亲 RIL / F2 | QTL IciMapping 5.0、R/qtl | 区间作图、QTL×E、上位性 |
| CSSL / NAM | QTL IciMapping（CSL/NAM 模块） | 染色体片段代换系定位 |
| 极端表型混池 | BSA-seq + ΔSNP-index | 快速定位，配合 InDel 验证 |

### GWAS 实例命令线索

TASSEL 5 MLM（Q+K）：用 PCA 前 5 个主成分作 Q 矩阵，Centered-IBS 算 kinship，optimum compression + P3D；按年份、氮水平及 BLUP 做多组关联，R `qvalue` 控制 FDR。
rMVP：GLM/MLM/FarmCPU，显著阈值如 −lgP=5，候选区间为显著 SNP 上下游各 200 kb（或按 LD 衰减距离）。
候选基因：从 Rice Genome Annotation Project 取区间内基因 → SNP-Seek 取 SNP → SnpEff 注释 → PLINK 单倍型 → ANOVA + Tukey HSD 检验。

### 水稻 NUE 定位实例（可作模板）

- 籼稻 RIL QTL：Liu X, et al. **Front Plant Sci** 2022;13:992225. PMID 36212385（261 RIL、2345 bin marker、双氮水平、7 性状）。
- NAC42–NPF6.1 GWAS：Tang Y, et al. **Nat Commun** 2019;10. DOI 10.1038/s41467-019-13187-1（TASSEL pipeline + PopLDdecay + 邻接树）。
- BSA-seq 定位 qNUE6：Yang X, et al. **Front Plant Sci** 2017;8:1634. PMID 28983307（ΔSNP-index + InDel 缩小到 266.5 kb）。
- 旱稻 NUE GWAS：Zhao et al. **Rice Science** 2021;28(4):379（TASSEL 5.2.31 MLM + BLUP，九组关联）。
- 苗期低氮/盐胁迫 GWAS：PMC10415682（mrMLM R 包，−log10P≥3，PLINK 1.9 单倍型）。

## 环节 D：多组学网络

### 转录组标准链

```bash
fastp -i R1.fq -I R2.fq -o clean_R1.fq -O clean_R2.fq
hisat2 -x rice_genome -1 clean_R1.fq -2 clean_R2.fq -S aligned.sam
featureCounts -a rice.gtf -o counts.txt aligned.sam
# R: DESeq2/edgeR 差异分析 → clusterProfiler GO/KEGG → WGCNA → Cytoscape
```

- 水稻基因组与注释：Rice Genome Annotation Project（MSU7）；RAP-DB。MSU7 与 RAP-DB 基因 ID 需转换（见 Front Plant Sci 2022;13:1006044 的做法）。
- WGCNA：用 `pickSoftThreshold` 选 power，`blockwiseModules` 构建无尺度网络，模块与 NUE 表型（如 IPO 指数）关联，取高 GS/MM 基因。
- 调控网络：GENIE3 推 TF–target，ConnecTF-Rice（rice.connectf.org）做 AUPR 与网络剪枝。
- 根际微生物组与 NRT1.1B：Zhang et al. **Nature Biotechnology** 2019;37:676–684. DOI 10.1038/s41587-019-0104-4——16S ASV（QIIME 2/DADA2）+ phyloseq/vegan。

## 环节 E：功能验证 Protocol

### ¹⁵N 示踪关键公式（Bio-protocol e1897）

根-冠运输活性 = SN / RN（地上部 ¹⁵N 含量 / 根系 ¹⁵N 含量）
¹⁵N-硝酸盐吸收活性 = (SN + RN) / (DWR × 3 h)（DWR 为根干重）
材料和步骤细节见 `protocols-and-literature.md` 的 Protocol 清单。

### 根系表型

- 水培 + 图像（SmartRoot/ImageJ）：适用于苗期 RSA，见 Sci Rep 2026（s41598-026-50828-0）。
- DIRT / 水浴图像 + 手工补充（shovelomics）：De Bauw P, et al. bioRxiv 2020, DOI 10.1101/2020.05.13.088369。
- X-ray CT 3D（RSAvis3D）：Teramoto S, et al. **Plant Methods** 2020, PMC7216661。
- 深度学习分割：RootPainter（Smith AG, et al. **New Phytologist** 2022;236:774–791, DOI 10.1111/nph.18387）+ RhizoVision Explorer。

## 可复现性检查表

- 记录 NUE 指标的明确定义与氮处理水平（低氮/高氮具体浓度）。
- 记录软件名 + 版本、随机种子、关键参数。
- 区分原始数据与派生数据，保存处理脚本。
- GWAS 报告显著阈值、FDR 方法、有效 SNP 数、LD 衰减距离。
