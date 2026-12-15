# 可核实的 Protocol 与核心文献

本文件集中管理经过检索核实的 Protocol 与文献条目（含 DOI / PMID / 卷期）。回答用户文献类问题时优先从此取用；不要虚构条目。文末附"核查结论"，说明哪些期刊没有对应专文。

## 一、高水平期刊 Protocol（实验方法）

### ¹⁵N 示踪 / 氮吸收（最直接对应 NUE）

1. Liu Y, Hu B, Chu C. **¹⁵N-nitrate Uptake Activity and Root-to-shoot Transport Assay in Rice**. *Bio-protocol* 2016;6(16):e1897. DOI: 10.21769/BioProtoc.1897
   - 关键公式：根-冠运输活性 = SN/RN；¹⁵N-硝酸盐吸收活性 = (SN+RN)/(DWR×3 h)。改良木村 B 营养液、5 mM ¹⁵N-KNO₃、吸收 3 h。
2. Tang Z, Xu G. **Determination of Nitrate Uptake and Accumulation Using ¹⁵N in Rice Seedlings**. *Bio-protocol* 2013;3(16):e875. DOI: 10.21769/BioProtoc.875
   - 配套原始研究：Tang Z, Fan X, Li Q, et al. Knockdown of a rice stelar nitrate transporter alters long-distance translocation but not root influx. *Plant Physiol* 2012;160(4):2052–2063.
3. Li J, Zhang H, Gao J. **Protocol for detecting nutrient uptake and photosynthate partitioning in rice seedling using a non-invasive system**. *STAR Protocols* 2025;6(2):103707. PMID: 40173038; DOI: 10.1016/j.xpro.2025.103707
   - 非损伤系统同步测量养分吸收与光合产物分配。

### 表型指标与根系

4. Chen A, Arafat U, Ud Din A, et al. **Plant Physiological Data and Nitrogen Utilization**（Bio-protocol exchange 方法条目）——SPAD、烘干、消解与 NUEg/NUEb/NPE 计算：NUEg=YR/TN，NUEb=TD/TN，NPE=Δ(YR−Y0)/Δ(TN−TN0)。
5. De Bauw P, Ramarolahy JA, Senthilkumar K, et al. **Phenotyping Root Architecture of Soil-Grown Rice: A Robust Protocol Combining Manual Practices with Image-based Analyses**. *bioRxiv* 2020. DOI: 10.1101/2020.05.13.088369
   - 提出水浴成像（DIRT）+ 手工补测侧根密度、二级分枝、节根粗度的整合方案。
6. Teramoto S, Takayasu S, Kitomi Y, et al. **High-throughput three-dimensional visualization of root system architecture of rice using X-ray computed tomography**. *Plant Methods* 2020;16:43. PMCID: PMC7216661
   - 方法命名 RSAvis3D，CT 扫描+重建约 10 min，图像处理 2 min，可做 4D RSA。
7. Smith AG, Han E, Petersen J, et al. **RootPainter: deep learning segmentation of biological images with corrective annotation**. *New Phytologist* 2022;236(2):774–791. DOI: 10.1111/nph.18387

## 二、定义工作流的核心研究文献

### 定位与遗传解析

- Liu X, Jiang H, Yang J, et al. **Comprehensive QTL analyses of nitrogen use efficiency in indica rice**. *Front Plant Sci* 2022;13:992225. PMID: 36212385; PMCID: PMC9539535; DOI: 10.3389/fpls.2022.992225
- Yang X, Xia X, Zhang Z, et al. **QTL Mapping by Whole Genome Re-sequencing and Analysis of Candidate Genes for Nitrogen Use Efficiency in Rice**. *Front Plant Sci* 2017;8:1634. PMID: 28983307; PMCID: PMC5613164
- Tang Y, et al. **Genome-wide associated study identifies NAC42-activated nitrate transporter conferring high nitrogen use efficiency in rice**. *Nat Commun* 2019;10. DOI: 10.1038/s41467-019-13187-1
- Zhao et al. **Genome-wide association study of nitrogen use efficiency and agronomic traits in upland rice**. *Rice Science* 2021;28(4):379（TASSEL 5.2.31 MLM + BLUP）
- **Identification of QTL controlling NUE-related traits in rice at seedling stage under salt condition by GWAS**. PMCID: PMC10415682（mrMLM，−log10P≥3）
- **Mapping of Candidate Genes for Nitrogen Uptake and Utilization in Japonica Rice at Seedling Stage**. *Genes* 2024;15(3):327. PMCID: PMC10970145（GWAS 75 QTL + 单倍型 + RNA-seq）

### 组学网络

- Xin W, et al. **Integrative analysis of rice nitrogen response**. *Int J Mol Sci* 2019;20(9):2349. PMID: 31083591; DOI: 10.3390/ijms20092349（TopHat2/Cufflinks/edgeR/GOseq/KOBAS/MEME/Cytoscape）
- Wang W, Xin W, Chen N, et al. **Transcriptome and Co-Expression Network Analysis Reveals the Molecular Mechanism of Rice Root Systems in Response to Low-Nitrogen Conditions**. *Int J Mol Sci* 2023;24(6):5290. DOI: 10.3390/ijms24065290（topGO/clusterProfiler + WGCNA + Cytoscape 3.9.1）
- Shanks et al. **Validation of a high-confidence regulatory network for gene-to-NUE phenotype in field-grown rice**. *Front Plant Sci* 2022;13:1006044. DOI: 10.3389/fpls.2022.1006044（WGCNA + GENIE3 + ConnecTF-Rice，MSU7/RAP-DB ID 转换）
- Zhang et al. **NRT1.1B natural variation links root microbiome to nitrogen utilization**. *Nature Biotechnology* 2019;37(6):676–684. DOI: 10.1038/s41587-019-0104-4

### 田间大数据与表型口径

- Coggins S, McDonald AJ, Silva JV, et al. **Data-driven strategies to improve nitrogen use efficiency of rice farming in South Asia**. *Nature Sustainability* 2025;8:22–33. DOI: 10.1038/s41893-024-01496-3
- Coggins S, et al. **Different quantification approaches for nitrogen use efficiency lead to divergent estimates with varying advantages**. *Nature Sustainability* 2021. DOI: 10.1038/s43016-021-00263-3
- Sharma N, Sinha VB, Gupta N, et al. **Phenotyping for Nitrogen Use Efficiency: Rice Genotypes Differ in N-Responsive Germination, Oxygen Consumption, Seed Urease Activities, Root Growth, Crop Duration, and Yield at Low N**. *Front Plant Sci* 2018;9:1452. PMID: 30327662
- Madan B, Raghuram N. **Phenotypic, Physiological, and Gene Expression Analysis for Nitrogen and Phosphorus Use Efficiencies in Three Popular Genotypes of Rice**. *Plants* 2024;13(18):2567. PMID: 39339542

### 高水平 NUE 机制研究（背景与目标基因）

- Huang Y, Ji Z, Tao Y, et al. **Improving rice nitrogen-use efficiency by modulating a novel monouniquitination machinery for optimal root plasticity response to nitrogen**. *Nature Plants* 2023;9(11):1902–1914. PMID: 37798338; DOI: 10.1038/s41477-023-01533-7（RNR10–DNR1–auxin 模块）
- Wu W, Dong X, Chen G, et al. **The elite haplotype OsGATA8-H coordinates nitrogen uptake and productive tiller formation in rice**. *Nature Genetics* 2024. DOI: 10.1038/s41588-024-01795-7
- **The indica nitrate reductase gene OsNR2 allele enhances rice yield potential and nitrogen use efficiency**. *Nat Commun* 2019. DOI: 10.1038/s41467-019-13110-8

## 三、软件方法学文献（引用格式）

- Bradbury PJ, Zhang Z, Kroon DE, et al. TASSEL: software for association mapping of complex traits in diverse samples. *Bioinformatics* 2007;23(19):2633–2635.
- Lipka AE, Tian F, Wang Q, et al. GAPIT: genome association and prediction integrated tool. *Bioinformatics* 2012;28(18):2397–2399. DOI: 10.1093/bioinformatics/bts444
- Zhang Z, Ersoz E, Lai CQ, et al. Mixed linear model approach adapted for genome-wide association studies. *Nat Genet* 2010;42:355–360. DOI: 10.1038/ng.546
- Liu X, Huang M, Fan B, Buckler ES, Zhang Z. Iterative Usage of Fixed and Random Effect Models for Powerful and Efficient Genome-Wide Association Studies (FarmCPU). *PLoS Genet* 2016;12(2):e1005767.
- Yin L, Zhang H, Tang Z, et al. rMVP: A Memory-efficient, Visualization-enhanced, and Parallel-accelerated tool for Genome-Wide Association Study. *GPB* 2021.
- Wen YJ, Zhang H, Ni YL, et al. Methodological implementation of mixed linear models in multi-locus genome-wide association studies. *Brief Bioinform* 2018;19(4):700–712. DOI: 10.1093/bib/bbw145
- Langfelder P, Horvath S. WGCNA: an R package for weighted correlation network analysis. *BMC Bioinformatics* 2008;9:559.

## 四、核查结论（重要）

- **Nature Protocols**：本次检索未找到题名/摘要明确聚焦水稻 NUE 或氮吸收数据分析的 Protocol。
- **Current Protocols**：未检索到直接以水稻 NUE 数据分析为主题的 Protocol。
- **Springer Protocols**：仅见章节 "Systems approaches to improve nitrogen management in rice"（doi 10.1007/978-94-017-0754-1_21），属 ORYZA/SARP 模型与系统方法章节，非 step-by-step Protocol。
- 真正可直接核实、对应水稻 NUE 的 Protocol 主要是 Bio-protocol 的 e1897、e875 与 STAR Protocols 的 103707。回答用户时据此如实说明，避免声称存在不存在的专文。
