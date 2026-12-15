#!/usr/bin/env bash
# 复现本项目全部分析。需要 skill 已安装在 ~/.workbuddy/skills/research-data-viz/
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SKILL="${SKILL_DIR:-$HOME/.workbuddy/skills/research-data-viz}"
DATA="$ROOT/data"; FIG="$ROOT/figures"
mkdir -p "$FIG"

echo "=== 阶段2: 数据体检 ==="
python "$SKILL/scripts/data_audit.py" "$DATA/paper_reported_percentages.csv" --json "$DATA/audit_percentages.json"

echo "=== 阶段4: 出版级可视化 ==="
python "$SKILL/scripts/plot_publication.py" "$DATA/paper_reported_percentages.csv" --kind bar --x metric --y percentage --out "$FIG/fig1_haplotype.png" --title "OsMADS2/OsMADS16 haplotype composition (paper-reported)" --ylab "Percentage (%)" --rotate 30
python "$SKILL/scripts/plot_publication.py" "$DATA/mapping_population.csv" --kind bar --x population --y size --out "$FIG/fig2_population.png" --title "Mapping populations for OsMADS2 cloning" --ylab "Number of plants"
python "$SKILL/scripts/plot_publication.py" "$DATA/n15_demo.csv" --kind box --x genotype --y n15_uptake --out "$FIG/fig3_n15.png" --title "15NO3- uptake by genotype (DEMO data, not paper)" --ylab "15N uptake (a.u.)" --jitter
python "$SKILL/scripts/plot_publication.py" "$DATA/nitrogen_levels.csv" --kind line --x level --y KNO3_mM --out "$FIG/fig4_nlevels.png" --title "KNO3 concentration across N levels" --ylab "KNO3 (mM)"

echo "=== 完成。输出目录: $FIG ==="
ls -la "$FIG"
