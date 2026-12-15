#!/usr/bin/env Rscript
# ============================================================
# RNA-seq 差异表达复现脚本
# 复现 Qin et al. 2026 Sci Adv: WYJ7-D vs osmads2/OsMADS16-RNAi 双抑制株系
# 论文标准: fold change > 1.5 且 P < 0.05
# 本脚本额外输出 BH-FDR (<0.1) 列，用于论文缺失的多重检验校正评估
#
# 输入: 基因 x 样本的 raw counts 矩阵 (TSV, 第一列为基因ID)
#       样本名需能通过 --group-file 分组 (control / treatment)
# 用法:
#   Rscript deg_from_counts.R --counts counts.tsv --groups groups.tsv --out results/deg.tsv
# ============================================================

suppressPackageStartupMessages({
  library(DESeq2)
  library(dplyr)
})

set.seed(20261215)

args <- commandArgs(trailingOnly = TRUE)
if (length(args) == 0) {
  cat("用法: Rscript deg_from_counts.R --counts <counts.tsv> --groups <groups.tsv> --out <out.tsv> [--fc 1.5] [--pval 0.05]\n")
  quit(status = 1)
}

parse_args <- function(args) {
  idx <- function(flag) match(flag, args)
  getval <- function(flag, default = NULL) {
    i <- idx(flag)
    if (is.na(i)) return(default)
    return(args[i + 1])
  }
  list(
    counts = getval("--counts"),
    groups = getval("--groups"),
    out    = getval("--out", "results/deg.tsv"),
    fc     = as.numeric(getval("--fc", "1.5")),
    pval   = as.numeric(getval("--pval", "0.05"))
  )
}
opt <- parse_args(args)
stopifnot(!is.null(opt$counts), !is.null(opt$groups), file.exists(opt$counts), file.exists(opt$groups))

cat("=== 环境信息 ===\n")
cat("R version:", R.version.string, "\n")
cat("DESeq2:", as.character(packageVersion("DESeq2")), "\n\n")

# -------- 读取数据 --------
cts <- read.delim(opt$counts, row.names = 1, check.names = FALSE, stringsAsFactors = FALSE)
grp <- read.delim(opt$groups, stringsAsFactors = FALSE)  # 两列: sample, condition
stopifnot(all(grp$sample %in% colnames(cts)))
cts <- cts[, grp$sample, drop = FALSE]
grp$condition <- factor(grp$condition, levels = c("control", "treatment"))

cat("样本数:", ncol(cts), " 基因组:", nrow(cts), "\n")
cat("分组:\n"); print(table(grp$condition))

# -------- DESeq2 --------
dds <- DESeqDataSetFromMatrix(countData = cts, colData = grp, design = ~ condition)
dds <- dds[rowSums(counts(dds)) > 10, ]   # 低表达过滤
dds <- DESeq(dds)
res <- results(dds, contrast = c("condition", "treatment", "control"), alpha = opt$pval)

# -------- 整理结果 --------
df <- as.data.frame(res) %>% mutate(gene = rownames(.)) %>% select(gene, everything())
df$padj_bh <- p.adjust(df$pvalue, method = "BH")          # 显式 BH 校正
df$abs_log2fc <- abs(df$log2FoldChange)
df$fc_linear <- 2^df$log2FoldChange
df$pass_paper <- (df$abs_log2fc > log2(opt$fc)) & (df$pvalue < opt$pval) & !is.na(df$pvalue)
df$pass_strict <- df$pass_paper & (df$padj_bh < 0.1)

cat("\n=== 差异表达统计 ===\n")
cat("论文标准 (|FC|>", opt$fc, ", P<", opt$pval, "): ", sum(df$pass_paper, na.rm=TRUE), " 个基因\n", sep="")
cat("加 BH-FDR<0.1 严格标准: ", sum(df$pass_strict, na.rm=TRUE), " 个基因\n", sep="")
cat("提示: 论文报告 RNA-seq 与 CUT&Tag 交集 674 个候选靶基因，")
cat("请用本结果的目标基因列表与 CUT&Tag 靶基因做 Venn 取交集核对。\n")

dir.create(dirname(opt$out), recursive = TRUE, showWarnings = FALSE)
write.table(df %>% arrange(pvalue), opt$out, sep = "\t", quote = FALSE, row.names = FALSE)
cat("写出:", opt$out, "\n")

# -------- 关键靶基因核查 --------
targets <- c("OsNRT1.1B", "OsNPF2.4", "OsNIA1", "OsNIA2", "OsYUCCA6", "OsTAA1")
cat("\n=== 论文关键靶基因（若基因ID命名匹配）===\n")
hit <- df[grepl(paste(targets, collapse="|"), df$gene), ]
if (nrow(hit) > 0) print(hit %>% select(gene, log2FoldChange, pvalue, padj_bh, pass_paper)) else cat("未匹配到，请用 MSU/RAP ID 重新映射。\n")

sessionInfo()
