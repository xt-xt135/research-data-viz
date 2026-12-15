#!/usr/bin/env Rscript
# ============================================================
# 3K 水稻单倍型 + 系统发育复现（Qin et al. 2026 Figure 8A,B）
# 数据来源: Rice SNP-Seek (https://snp-seek.irri.org), 3024 份
# 论文方法: MAF≥0.01, 缺失≤0.2, 基因体及上游3kb变异, RAxML ML树 1000 bootstrap, iTOL 注释
# 单倍型: OsMADS2 3 类(hap.I含3896bp SV/籼, hap.II无SV/粳, hap.III), hap.I+II占98.1%
#
# 输入: VCf 或已整理矩阵; 本脚本以变异矩阵(行=位点,列=材料,值=0/1/2/NA)为例
# 用法: Rscript haplotype_3k.R --matrix variants.tsv --meta meta.tsv --out results/hap
# ============================================================

suppressPackageStartupMessages({ library(ape); library(dplyr) })
set.seed(20261215)

args <- commandArgs(trailingOnly = TRUE)
if (length(args) == 0) { cat("用法: Rscript haplotype_3k.R --matrix <m.tsv> --meta <meta.tsv> --out <prefix>\n"); quit(status=1) }
getval <- function(flag, def=NULL){ i<-match(flag,args); if(is.na(i)) def else args[i+1] }
mat_file <- getval("--matrix"); meta_file <- getval("--meta"); out <- getval("--out","results/hap")
stopifnot(file.exists(mat_file), file.exists(meta_file))

cat("R version:", R.version.string, "\n")

# -------- 读取 --------
m <- read.delim(mat_file, row.names=1, check.names=FALSE)     # 位点 x 材料
meta <- read.delim(meta_file, stringsAsFactors=FALSE)        # 列: accession, subpop
cat("位点数:", nrow(m), " 材料数:", ncol(m), "\n")

# -------- MAF 与缺失过滤（论文阈值）--------
maf <- apply(m, 1, function(x){ x<-x[!is.na(x)]; if(length(x)==0) return(0); min(mean(x==2,na.rm=TRUE), mean(x==0,na.rm=TRUE)) })
miss <- apply(m, 1, function(x) mean(is.na(x)))
keep <- maf >= 0.01 & miss <= 0.2
m_f <- m[keep, ]
cat("过滤后位点数:", nrow(m_f), "(MAF>=0.01, 缺失<=0.2)\n")

# -------- 单倍型聚类：按目标变异(如 SV 位点)定义 --------
# 3896-bp SV 通常编码为二态(0/1)。这里用所有过滤位点的等位基因模式做聚类
hap_pattern <- apply(m_f, 2, function(col) paste(col, collapse=""))
hap_counts <- table(hap_pattern)
cat("检测到的单倍型数:", length(hap_counts), "\n")

# 若已知 SV 位点，可直接三分群：示例（按某行 SV 的基因型）
# sv_row <- "SV_3896bp"; if (sv_row %in% rownames(m_f)) { ... }

# -------- 单倍型 x 亚群 交叉表（核对 hap.I~籼 / hap.II~粳）--------
meta$hap <- hap_pattern[meta$accession]
tab <- table(meta$hap, meta$subpop)
cat("\n=== 单倍型 x 亚群 ===\n"); print(tab)
write.table(tab, paste0(out,"_hap_x_subpop.tsv"), sep="\t", quote=FALSE)

# -------- 系统发育（RAxML 在命令行执行，此处导出 PHYLIP 矩阵）--------
# 论文用 RAxML ML + 1000 bootstrap，结果用 iTOL 可视化（在线）
dist_mat <- dist(t(as.matrix(m_f)), method="euclidean")
tree <- nj(dist_mat)   # 近似 NJ 树用于快速核查；正式分析请用 RAxML 命令：
#   raxmlHPC -f a -x 12345 -p 12345 -N 1000 -m GTRGAMMA -s aln.phy -n mads2 -T 8
write.tree(tree, paste0(out,"_nj_check.nwk"))
cat("导出近似 NJ 树用于快速核查:", paste0(out,"_nj_check.nwk"), "\n")
cat("正式发表级树请用 RAxML（命令见上方注释），并把 newick 上传 https://itol.embl.de 注释。\n")
cat("关键核对: hap.I(含SV)应主要落在 indica 分支; hap.II(无SV)落在 japonica 分支。\n")
