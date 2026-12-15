---
name: rice-nue-analysis
description: 水稻氮素利用效率（NUE / Nitrogen Use Efficiency）数据分析工作流的领域指南。当用户需要设计或执行水稻 NUE 的 GWAS/QTL 定位、转录组与 WGCNA 网络、¹⁵N 示踪与根系表型、NUE 指标计算，或询问该领域主流软件（PLINK、TASSEL、GAPIT、rMVP、GEMMA、mrMLM、QTL IciMapping、R/qtl、DESeq2、WGCNA 等）的官方文档、方法学文献与高水平期刊 Protocol（Bio-protocol、STAR Protocols、Nature Protocols、Current Protocols）时使用。触发词包括"水稻氮素利用效率""NUE 工作流""rice NUE GWAS""氮效率 QTL""¹⁵N 示踪 Protocol""低氮转录组 WGCNA"。This skill should be used when a user designs or executes a rice nitrogen-use-efficiency analysis workflow, or asks for the domain's software documentation, methodological papers, and published protocols.
agent_created: true
---

# 水稻氮素利用效率（NUE）数据分析工作流

## Overview

水稻 NUE 是典型的复杂数量性状，涉及氮吸收、同化、转运与再运转，以及根系构型、分蘖、产量等多个表型层次。本 skill 把一个完整 NUE 分析拆解为五个可拼装环节，并给出每个环节经过核实的软件、官方文档、方法学文献与 Protocol。目标是把"问什么软件/什么文献/怎么串起来"变成可复用的确定答案，而不是每次重新检索和猜测。

## 关键事实（务必先向用户说明）

- 与 16S 扩增子领域不同，**目前公开文献中没有一篇以"水稻 NUE 数据分析工作流"为题、专门发表在 Nature Protocols / Current Protocols / STAR Protocols 的 Protocol**。可核实的高水平 Protocol 主要是水稻氮素生理与 ¹⁵N 示踪的实验方法（Bio-protocol、STAR Protocols），以及可作为工作流模块的通用生信工具方法学论文。不要虚构此类专文。
- 所有文献在 `references/` 中给出 DOI / PMID / 卷期，便于核验。回答用户时优先引用这些已核实条目，不确定的条目明确标注"未核实"。

## 工作流五环节决策树

按用户手上的**数据类型**选择入口，再向下游推进：

1. **只有田间/盆栽表型数据** → 环节 A（NUE 指标计算）→ 环节 B（基因型 QC，若有基因型）→ 环节 C（定位）
2. **有自然群体基因型 + 表型** → 环节 B → 环节 C（GWAS：TASSEL/GAPIT/rMVP/GEMMA/mrMLM）
3. **有双亲群体（RIL/CSSL/NAM）** → 环节 C（QTL IciMapping / R/qtl）
4. **有 RNA-seq / 代谢组** → 环节 D（DESeq2/edgeR → WGCNA → Cytoscape）
5. **要做功能验证** → 环节 E（¹⁵N 示踪 / 根系表型 / 非损伤离子流）
6. **用户要文献清单或 Protocol 汇总** → 直接查 `references/protocols-and-literature.md` 与 `references/software-and-tools.md`

环节之间不是必须全做：按用户实际数据裁剪，并在回答中说明每一步的输入输出。

## 环节 A — 表型与 NUE 指标计算

先明确 NUE 口径（这是所有下游分析的分母分子基础），常用：AE（农学效率）、PE（生理效率）、RE（回收效率）、PFP（偏生产力）、NUEg（籽粒产量/植株总氮）、NUEb（干物质/总氮）、NPE（氮生理效率）。

- 计算脚本：`scripts/nue_metrics.py`，输入表型 CSV，输出各 NUE 指标；运行 `python scripts/nue_metrics.py --help` 查看用法。
- 多环境/多年数据用 BLUP（R 包 `lme4`/`nlme`/`asreml`）校正，再进入定位。
- 口径差异的方法学必读与 R 建模工具见 `references/workflow-details.md`。

## 环节 B — 基因型 QC 与群体结构

- PLINK 1.9：MAF、缺失率、杂合率过滤；PCA、kinship、LD 剪枝、格式转换。
- 水稻变异资源：SNP-Seek（3K RGP）、Rice Genome Annotation Project（MSU/RGAP）、RAP-DB。
- 官方网址与引用格式见 `references/software-and-tools.md`。

## 环节 C — 遗传定位

- 自然群体 GWAS：TASSEL 5（MLM Q+K）、GAPIT 3/4（CMLM/MLM/GS）、rMVP（GLM/MLM/FarmCPU）、GEMMA/EMMAX、mrMLM（多位点）。
- 双亲群体：QTL IciMapping 5.0（BIP/MET/CSL/NAM）、R/qtl。
- 极端混池：BSA-seq + ΔSNP-index + InDel 验证。
- 候选基因：按 LD 衰减定区间，SnpEff 注释，单倍型 + ANOVA/Tukey 检验。
- 工具选择对照表、命令线索与水稻 NUE 定位实例文献见 `references/workflow-details.md` 和 `references/protocols-and-literature.md`。

## 环节 D — 多组学网络

- 转录组标准链：fastp → HISAT2 / STAR → featureCounts → DESeq2 / edgeR → clusterProfiler(GO/KEGG) → WGCNA → Cytoscape。
- 低氮/氮响应研究常加：MEME/FIMO 查 TF motif、mGWAS、WGCNA 模块与 NUE 表型关联。
- 水稻低氮根系实例（IJMS 2023;24:5290）与田间 NUE 调控网络实例（Front Plant Sci 2022;13:1006044）见 `references/protocols-and-literature.md`。

## 环节 E — 功能验证 Protocol

优先给出经核实的实验 Protocol（含 DOI 与关键计算公式）：

- Liu Y, Hu B, Chu C. ¹⁵N-nitrate Uptake Activity and Root-to-shoot Transport Assay in Rice. **Bio-protocol** 2016;6(16):e1897. DOI: 10.21769/BioProtoc.1897
- Tang Z, Xu G. Determination of Nitrate Uptake and Accumulation Using 15N in Rice Seedlings. **Bio-protocol** 2013;3(16):e875. DOI: 10.21769/BioProtoc.875
- Li J, Zhang H, Gao J. Protocol for detecting nutrient uptake and photosynthate partitioning in rice seedling using a non-invasive system. **STAR Protocols** 2025;6(2):103707. PMID 40173038
- 根系构型、X-ray CT、RootPainter 等表型 Protocol 见 `references/protocols-and-literature.md`。

## 使用原则

- 回答文献/Protocol 问题时，从 `references/` 精确取用，附带 DOI/PMID，不凭记忆生成条目。
- 回答"怎么分析"问题时，先问清数据类型（表型 / 群体基因型 / 组学 / 验证），再给裁剪后的流程，不堆砌全套环节。
- 建议用户对 NUE 指标写出明确定义与氮处理水平，并记录软件版本与随机种子以保证可复现。
- 需要具体数值计算时，优先使用 `scripts/nue_metrics.py`，避免手工算错。

## Resources

### references/
- `workflow-details.md`：五环节详细流程、NUE 指标定义与公式、R/命令行线索、口径方法学。
- `software-and-tools.md`：软件清单、官方文档 URL、方法学引用格式、水稻数据库。
- `protocols-and-literature.md`：可核实的 Protocol 与核心文献（含 DOI/PMID/卷期）及核查结论。

### scripts/
- `nue_metrics.py`：由表型数据计算 AE/PE/RE/PFP/NUEg/NUEb/NPE 等指标，支持 CSV 输入输出。
