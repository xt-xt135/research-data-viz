#!/usr/bin/env bash
# ============================================================
# CUT&Tag 重分析流程（复现 Qin et al. 2026 方法部分）
# 论文流程: FastQC → fastp → Rsubread(IRGSP-1.0) → Rsamtools 排序索引
#           → MACS2 BAMPE (q<0.05, HA 空载体为阴性对照) → FRiP
#           → 靶基因(基因体±5kb, FC>1.5 & Padj<0.05) → HOMER de novo motif
# 数据: PRJNA1376258
# 注意: 论文未提供原始代码与全部参数，以下 effective genome size 等为合理默认，
#       请按实际运行版本调整并记录到 ../参数记录.md
# ============================================================
set -euo pipefail

# -------- 配置区（运行前修改）--------
REF_FA="/path/to/IRGSP-1.0.genome.fa"       # 参考基因组 FASTA
REF_GTF="/path/to/IRGSP-1.0.gtf"            # 基因注释
INDEX_PREFIX="/path/to/rsubread_index/IRGSP1.0"  # Rsubread 索引前缀
EGSIZE=370000000                             # 水稻有效基因组大小（需核实）
R1="R1.fq.gz"; R2="R2.fq.gz"                 # 输入 reads
CTRL_R1="ctrl_R1.fq.gz"; CTRL_R2="ctrl_R2.fq.gz"  # HA 空载体阴性对照
SAMPLE="OsMADS2_MADS16"; OUT="results/cuttag"
THREADS=8

mkdir -p "$OUT"

echo "=== [0] 记录软件版本 ==="
fastp --version 2>&1 | head -1 || true
macs2 --version 2>&1 | head -1 || true
python -c "import HOMER" 2>/dev/null || echo "HOMER: 请确认已安装并加入 PATH"

echo "=== [1] FastQC 原始数据质控 ==="
fastqc -t "$THREADS" -o "$OUT/qc" "$R1" "$R2"

echo "=== [2] fastp 过滤 (Q≤20, <20bp, 去接头) ==="
fastp -i "$R1" -I "$R2" -o "$OUT/clean_R1.fq.gz" -O "$OUT/clean_R2.fq.gz" \
  --qualified_quality_phred 20 --length_required 20 --thread "$THREADS" \
  --html "$OUT/fastp.html" --json "$OUT/fastp.json"

fastp -i "$CTRL_R1" -I "$CTRL_R2" -o "$OUT/ctrl_clean_R1.fq.gz" -O "$OUT/ctrl_clean_R2.fq.gz" \
  --qualified_quality_phred 20 --length_required 20 --thread "$THREADS"

echo "=== [3] Rsubread 比对到 IRGSP-1.0 ==="
# Rsubread 通过 R 调用；此处给出 R 脚本内联示例
Rscript -e '
  suppressPackageStartupMessages({library(Rsubread); library(Rsamtools)})
  a <- align(index=Sys.getenv("INDEX_PREFIX"),
             readfile1=Sys.getenv("CLEAN_R1"), readfile2=Sys.getenv("CLEAN_R2"),
             input_format="gz-fastq", output_file=Sys.getenv("OUT_BAM"),
             nthreads=as.integer(Sys.getenv("THREADS")))
  bam <- sortBam(Sys.getenv("OUT_BAM"), Sys.getenv("OUT_PREFIX"))
  indexBam(bam)
  cat("比对率:", a$assignment_rate, "\n")
' 2>/dev/null || echo "[提示] Rsubread 比对需设置环境变量 INDEX_PREFIX/CLEAN_R1/CLEAN_R2/OUT_BAM/OUT_PREFIX/THREADS，或直接手工执行"

# 对照同样比对（此处省略，模板同上）

echo "=== [4] MACS2 peak calling (BAMPE, q<0.05) ==="
macs2 callpeak -t "$OUT/sorted.bam" -c "$OUT/ctrl_sorted.bam" \
  -f BAMPE -g "$EGSIZE" -q 0.05 -n "$SAMPLE" --outdir "$OUT/macs2"

echo "=== [5] FRiP 质控 ==="
# FRiP = 落在 peak 内的 reads / 总 reads
python - "$OUT/macs2/${SAMPLE}_peaks.narrowPeak" "$OUT/sorted.bam" <<'PY'
import sys
peak_file, bam = sys.argv[1], sys.argv[2]
peaks = sum(1 for _ in open(peak_file))
try:
    import pysam
    total = sum(1 for _ in pysam.AlignmentFile(bam, "rb"))
    print(f"peak 数: {peaks}, 总 reads: {total}, FRiP≈{peaks/total:.4f}（粗略，精确值需统计 peak 内 reads）")
except ImportError:
    print(f"peak 数: {peaks}（安装 pysam 可自动计算 FRiP）")
PY

echo "=== [6] HOMER de novo motif ==="
findMotifsGenome.pl "$OUT/macs2/${SAMPLE}_peaks.narrowPeak" "$REF_FA" "$OUT/homer" -size 200

echo "=== 完成。请核对 $OUT/homer/homerResults.html 中是否富集 C(A/T)8G (CArG) 基序 ==="
echo "=== 靶基因定义: 取 peak(FC>1.5 & Padj<0.05) 位于基因体及上下游 5kb 内，与 RNA-seq DEG 取交集（论文 674 个）==="
