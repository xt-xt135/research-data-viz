# 软件、官方文档与水稻数据库

本文件列出水稻 NUE 工作流各环节的主流软件、官方文档 URL 与方法学引用格式。回答用户时据此给出可点击的官方链接与规范引用。

## 数据与表型统计

| 工具 | 用途 | 官方 / 文档 |
|---|---|---|
| R / RStudio | NUE 指标、BLUP、统计建模 | cran.r-project.org；posit.co |
| `npreg` | 平滑样条（施氮量–产量/NUE 响应） | CRAN |
| `ranger` + `caret` | 随机森林建模 | CRAN |
| `lme4` / `nlme` / `asreml` | 多环境 BLUP / 混合模型 | CRAN / VSN International |

## 基因型 QC 与群体结构

| 工具 | 用途 | 官方文档 | 方法学引用 |
|---|---|---|---|
| PLINK 1.9 | SNP 过滤、PCA、kinship、LD 剪枝、格式转换 | zzz.nyspi.org/plink（Purcell Lab，含 PDF 文档） | Purcell S, et al. **Am J Hum Genet** 2007 |
| SNP-Seek | 3K Rice Genomes Project 变异查询 | snp-seek.irri.org | Mansueto L, et al. **NAR** 2017 |
| Rice Genome Annotation Project (MSU/RGAP) | 水稻基因组与基因注释 | rice.uga.edu | Kawahara Y, et al. **Plant J** 2013 |
| RAP-DB | 水稻基因组注释（另一套 ID） | rapdb.dna.affrc.go.jp | — |
| SnpEff | 变异注释 | pcingola.github.io/SnpEff | Cingolani P, et al. **Fly** 2012 |

## GWAS 与定位

| 工具 | 用途 | 官方 / 文档 | 方法学引用 |
|---|---|---|---|
| TASSEL 5 | MLM（Q+K）、LD、单倍型 | tassel.bitbucket.io | Bradbury PJ, et al. **Bioinformatics** 2007;23:2633–2635 |
| GAPIT 3/4 | CMLM/MLM、GS | github.com/jiabowang/GAPIT | Lipka AE, et al. **Bioinformatics** 2012;28:2397–2399（GAPIT）；Wang J, Zhang Z. **GPB** 2021（v3）；Mol Biol Evol 2026（v4, msag107）|
| rMVP | GLM/MLM/FarmCPU，省内存、可视化 | github.com/xiaolei-lab-rNPC/rMVP | Yin L, et al. **GPB** 2021 |
| GEMMA | 混合模型 GWAS | github.com/genetics-statistics/GEMMA | Zhou X, Stephens M. **Nat Genet** 2012;44:356–362 |
| EMMAX | 大样本混合模型 | genetics.stat.uiuc.edu/~hzhou/emmax | Kang HM, et al. **Nat Genet** 2010;42:348–354 |
| mrMLM / 3VmrMLM | 多位点 GWAS、QTN×E、上位性 | hriz农作物多位点GWAS 包（CRAN/GitHub） | Wen YJ, et al. **Brief Bioinform** 2018;19:700–712, DOI 10.1093/bib/bbw145 |
| BLINK / FarmCPU | 高效多位点模型 | GAPIT 内置 | Huang M, et al. **GigaScience** 2019；Liu X, et al. **PLoS Genet** 2016;12:e1005767 |
| QTL IciMapping 5.0 | 双亲群体 QTL、QTL×E、CSL/NAM | 中国农科院作科所 ics.caas.cn（免费，含 12 模块） | Meng L, et al. **Mol Breed** 2015 |
| R/qtl | 实验群体 QTL 作图 | rqtl.org（当前 v1.74） | Broman KW, Wu H, et al. **Bioinformatics** 2003 |
| PopLDdecay | LD 衰减计算 | github.com/BGI-shenzhen/PopLDdecay | Zhang C, et al. **Bioinformatics** 2019 |
| PLINK 单倍型 | 单倍型分析、关联 | zzz.nyspi.org/plink | — |

## 转录组与网络

| 工具 | 用途 | 官方 / 文档 |
|---|---|---|
| fastp | 测序数据质控过滤 | github.com/OpenGene/fastp |
| HISAT2 | 剪接比对 | ccbb.eng.utoronto.ca/hisat2 |
| STAR | 剪接比对 | github.com/alexdobin/STAR |
| featureCounts | reads 计数 | bioinf.wehi.edu.au/featureCounts |
| DESeq2 | 差异表达（Bioconductor） | bioconductor.org/packages/DESeq2 |
| edgeR | 差异表达（Bioconductor） | bioconductor.org/packages/edgeR |
| clusterProfiler | GO/KEGG 富集 | bioconductor.org/packages/clusterProfiler |
| WGCNA | 加权共表达网络 | horvathlab.github.io/WGCNA（R 包） |
| Cytoscape | 网络可视化 | cytoscape.org |
| MEME Suite / FIMO | TF motif 分析 | meme-suite.org |
| GENIE3 | 调控网络推断 | CRAN GENIE3 |
| ConnecTF-Rice | TF-target 验证与网络剪枝 | rice.connectf.org |

## 根系表型与功能验证

| 工具 | 用途 | 官方 / 文档 |
|---|---|---|
| WinRHIZO / LA-S | 扫描根系形态 | 商业软件（Regent Instruments）|
| SmartRoot | ImageJ 根系分析插件 | smartroot.uliege.be |
| DIRT | 数字根系图像分析 | github.com/BadriRootLab/DIRT |
| RootPainter | 深度学习根系分割 | github.com/AbeSmith/RootPainter |
| RhizoVision Explorer | 根系图像表型 | rootphenomics.iastate.edu/rhizovision-explorer |
| RSAvis3D | X-ray CT 3D 根系可视化 | Teramoto et al. 2020（见文献）|
| 同位素比质谱 | ¹⁵N 含量测定 | Thermo MAT253 / Delta Plus XP 等 |

## 综合工具包

Rice-skills（github.com/shuke-bio/Rice-skills；Zenodo DOI 10.5281/zenodo.23599769）——开源水稻多组学与育种分析技能库，18 模块，覆盖转录组、代谢组、GWAS/TWAS/MR、泛基因组、单细胞、QTL/BSA、表型组等，含 CNS 级绘图。注意：其 demo 数据为程序生成的流程验证数据，不可用于生物学结论。
