#!/usr/bin/env Rscript
# ============================================================
# 单倍型频率 - 土壤氮含量相关性复现（Qin et al. 2026 Figure 8E, fig.S13E）
# 论文方法:
#   - 39 国/地区土壤总氮 (Global Soil Data set 5'x5', http://globalchange.bnu.edu.cn)
#   - 四个土层(0-4.5/4.5-9.1/9.1-16.6/16.6-28.9cm)面积+深度加权
#   - 水稻种植面积 HYDE 3.2.1 面积加权
#   - Pearson 相关: 土壤总氮 vs OsMADS2/OsMADS16 单倍型频率
# 结论: hap.I(含SV) 在低氮地区占优; hap.II 在高氮地区广泛栽培
#
# 用法: Rscript soilN_corr.R --data freq_soilN.tsv --out results/corr.txt
# 输入 TSV 列: country, hapI_freq, hapII_freq, soilN_total
# ============================================================

args <- commandArgs(trailingOnly = TRUE)
if (length(args)==0) { cat("用法: Rscript soilN_corr.R --data <freq_soilN.tsv> --out <corr.txt>\n"); quit(status=1) }
getval <- function(f,d=NULL){i<-match(f,args); if(is.na(i)) d else args[i+1]}
dat_file <- getval("--data"); out <- getval("--out","results/corr.txt")
stopifnot(file.exists(dat_file))
d <- read.delim(dat_file, stringsAsFactors=FALSE)
cat("国家/地区数:", nrow(d), "\n")

cat("\n=== Pearson 相关（论文方法）===\n")
r1 <- cor.test(d$hapI_freq, d$soilN_total, method="pearson")
r2 <- cor.test(d$hapII_freq, d$soilN_total, method="pearson")
cat(sprintf("OsMADS2 hap.I 频率 vs 土壤总氮: r=%.3f, P=%.3g\n", r1$estimate, r1$p.value))
cat(sprintf("OsMADS2 hap.II 频率 vs 土壤总氮: r=%.3f, P=%.3g\n", r2$estimate, r2$p.value))
msg <- if (r1$estimate < 0 && r2$estimate > 0) "方向符合论文结论：hap.I 负相关(低氮地区)，hap.II 正相关(高氮地区)" else "方向与论文不一致，请检查数据或国家归属"
cat("判读:", msg, "\n")
cat("注意: 相关≠因果；品种来源地归属误差与土壤数据尺度聚合均可能引入偏差。\n")

writeLines(c(
  sprintf("hapI_vs_soilN\tr=%.4f\tP=%.4g", r1$estimate, r1$p.value),
  sprintf("hapII_vs_soilN\tr=%.4f\tP=%.4g", r2$estimate, r2$p.value),
  paste("判读:", msg)
), out)
cat("写出:", out, "\n")

# 可选作图
# png("results/soilN_corr.png", width=900, height=600, res=120)
# plot(d$soilN_total, d$hapI_freq, xlab="Soil total N", ylab="hap.I frequency", pch=19, col="indianred")
# abline(lm(hapI_freq ~ soilN_total, d), col="indianred", lwd=2)
# dev.off()
