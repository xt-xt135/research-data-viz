# 复现方案总览（Reproduction Package）

针对 Qin et al. 2026 *Sci Adv* "OsMADS2-mediated hormonal cross-talk" 的分层复现包。

## 复现策略

论文**未提供原始代码**，表型原始数据不公开，关键材料需索取。因此采用**三层复现**：

- **层 1（计算复现，可立即执行）**：用公开组学数据重做 RNA-seq DEG、CUT&Tag peak/motif、3K 单倍型、土壤 N 相关；用文内公式复算 ¹⁵N 吸收速率。
- **层 2（湿实验复现，需材料/平台）**：按论文方法执行 ¹⁵N 示踪、qRT-PCR、互作/结合验证、田间试验。
- **层 3（正交验证）**：用不同数据来源/方法交叉验证核心结论（详见 `../verification/可靠性验证方案.md`）。

## 目录

```
reproduction/
├── README.md                  # 本文件
├── 参数记录.md                # 可复现性参数清单（软件版本、阈值、随机种子）
├── data/
│   ├── n15_example.csv        # ¹⁵N 公式演示数据（虚构，仅验算公式）
│   └── phenotype_example.csv  # NUE 指标演示数据（供 nue_metrics.py）
├── scripts/
│   ├── n15_uptake.py          # ¹⁵N 吸收速率公式复算（纯 Python）
│   ├── deg_from_counts.R      # RNA-seq 差异表达（DESeq2 + BH-FDR）
│   ├── cuttag_repro.sh        # CUT&Tag 重分析流程（fastp→Rsubread→MACS2→HOMER）
│   ├── haplotype_3k.R         # 3K 单倍型 + RAxML 系统发育 + 频率统计
│   └── soilN_corr.R           # 单倍型频率-土壤 N 相关分析
└── results/                   # 运行输出（.gitignore 占位）
```

## 快速开始

```bash
# 1) 公式验算（无需数据，立即运行）
python scripts/n15_uptake.py --demo

# 2) 用自带演示数据验算 ¹⁵N
python scripts/n15_uptake.py data/n15_example.csv -o results/n15_out.csv

# 3) skill 自带的 NUE 指标计算（若你有表型 CSV）
python <skill_dir>/scripts/nue_metrics.py data/phenotype_example.csv --help
```

## 重要提醒

1. `data/*.csv` 中的数值是**演示数据**，不是论文真实数据（论文未公开逐株表型）。真实分析请替换为自己的实测值或从图中 digitize。
2. 组学脚本需要用户先自行下载公开数据（登录号见 `../reports/02_可复现性评估.md`），并配置参考基因组索引。
3. 所有脚本显式打印软件版本与参数，运行后请保存日志到 `results/` 以满足可复现性要求。
