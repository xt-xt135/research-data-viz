# 水稻 NUE 文献复现与可靠性验证项目

> **对象文献**：Qin et al., *Enhancing rice nitrogen-use efficiency through OsMADS2-mediated hormonal cross-talk*, **Science Advances** 12(49): eaeh1492 (2026). DOI: [10.1126/sciadv.aeh1492](https://www.science.org/doi/10.1126/sciadv.aeh1492)
>
> **分析工具**：`rice-nue-analysis` skill（用户级技能，五环节工作流 + 已核实文献/Protocol 库 + NUE 计算脚本）
>
> **项目目标**：用 skill 分析该文献 → 给出分析结果 → 提供分层复现方案 → 设计可靠性验证实验
>
> 建立日期：2026-12-15

---

## 项目结构

```
rice-nue-OsMADS2-repro/
├── README.md                          # 本文件：总览与导航
├── reports/
│   ├── 01_文献分析报告.md              # ★ 用 skill 五环节框架解析文献
│   ├── 02_可复现性评估.md              # ★ 五维度可复现性评分与分层清单
├── reproduction/
│   ├── README.md                      # 复现包说明与快速开始
│   ├── 参数记录.md                    # 可复现性参数清单
│   ├── data/                          # 演示数据（非论文真实数据）
│   ├── scripts/                       # 可执行复现脚本
│   │   ├── n15_uptake.py              # ¹⁵N 吸收速率公式复算 ✅已测试
│   │   ├── nue_metrics.py             # skill 自带 NUE 指标脚本 ✅已测试
│   │   ├── deg_from_counts.R          # RNA-seq DEG + BH-FDR
│   │   ├── cuttag_repro.sh            # CUT&Tag 重分析流程
│   │   ├── haplotype_3k.R             # 3K 单倍型 + 系统发育
│   │   └── soilN_corr.R               # 单倍型-土壤氮相关
│   └── results/                       # 运行输出
└── verification/
    └── 可靠性验证方案.md               # ★ 7 项验证实验设计（V1-V7）
```

## 核心结论速览

**文献结论**：OsMADS2（与 OsMADS16 形成异源二聚体）是 GA-生长素交叉对话的核心节点，正向调控水稻氮代谢与产量；籼稻 OsMADS2 启动子 3896-bp SV 导致高表达，导入粳稻可提升 NUE 与产量。

**用 skill 框架判断**：本文属"图位克隆 + 分子机制 + 组学辅助"的机制论文，不是纯数据分析工作流。五环节中重点落在 A（表型/¹⁵N）、C（图位克隆，非 GWAS）、D（RNA-seq+CUT&Tag，非 WGCNA）、E（功能验证）。

**可复现性结论**：**6/10**。组学数据公开（4 个登录号），但作者**未提供原始代码**、表型原始数据不公开、关键材料需索取 → 无法端到端复现，采用"分层复现 + 正交验证"。

**可靠性结论**：证据链完整（遗传+分子+组学+田间），主要结论可信；但 3896-bp SV 因果性、多重检验校正、田间环境稳健性仍需验证（见 V3/V4/V5）。

## 立即可运行

```bash
cd reproduction
python scripts/n15_uptake.py --demo                          # 公式验算
python scripts/n15_uptake.py data/n15_example.csv -o results/n15_out.csv
python scripts/nue_metrics.py --help                         # skill 的 NUE 指标脚本
```

> 组学脚本（R/shell）需先下载公开数据并按 `参数记录.md` 填写路径与版本。

## 关键数据登录号

| 数据 | 登录号 |
|---|---|
| RNA-seq | PRJNA1375655 |
| CUT&Tag | PRJNA1376258 |
| 蛋白质组 | PXD071875 |
| 3K 基因组 | Rice SNP-Seek (snp-seek.irri.org) |

## 使用建议

1. 先看 `reports/01_文献分析报告.md` 理解文献与 skill 映射。
2. 再看 `reports/02_可复现性评估.md` 判断能复现到什么程度。
3. 按 `reproduction/README.md` 运行脚本。
4. 按 `verification/可靠性验证方案.md` 设计验证实验（分 P0/P1/P2 优先级）。
