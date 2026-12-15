---
name: research-data-viz
description: 面向科研数据分析与可视化的通用工作流。当用户提出科研数据分析需求、论文结果复现、实验数据处理、统计分析与作图、出版级图表（publication-quality figures）、数据可复现性评估、数据体检/EDA、组学或表型数据分析、以及"帮我分析这组数据/复现这篇论文的结果/画出符合期刊要求的图"等任务时使用。提供需求分析框架、方法选择决策表、可视化规范、可复现性清单与可执行脚本。
agent_created: true
---

# 科研数据分析与可视化工作流（Research Data Analysis & Visualization）

## Overview

科研数据分析不是"跑个脚本出张图"，而是一个从**需求澄清**到**可复现交付**的闭环。本 skill 把这个过程固化为五个阶段，让"分析什么、怎么分析、怎么画、怎么让人信"变成确定的流程，而不是每次凭直觉。

适用于：论文结果复现、实验数据处理、EDA/数据体检、统计建模、组学（RNA-seq 等）/表型/影像数据分析、出版级图表制作、可复现性评估。

## 核心原则（务必遵守）

1. **需求先行，不做假设**：动手前先明确研究问题、数据、口径、交付物。信息不全时用 `references/requirements-framework.md` 的问题清单询问，不猜。
2. **口径一致**：任何指标（尤其 NUE、效率、比率类）先写清定义与分子分母，再计算。
3. **先体检后分析**：拿到数据先跑 `scripts/data_audit.py`，看缺失、异常、分布、重复，再决定方法。
4. **方法可辩护**：每个统计方法要能说清"为什么选它"——参照 `references/method-decision-table.md`。
5. **出版级可视化**：图必须信息完整、色盲友好、矢量优先、带统计标注——规范见 `references/visualization-standards.md`，用 `scripts/plot_publication.py` 出图。
6. **可复现交付**：固定随机种子、记录软件版本与参数、输出数据字典与复现清单——模板见 `references/reproducibility-checklist.md`。
7. **诚实标注**：数据缺失/无代码/样本量不足/相关不等于因果，必须主动说明，不虚构数值与文献。

## 五阶段工作流

### 阶段 1 — 需求分析（Requirement Analysis）
- 用 `references/requirements-framework.md` 的 6 要素框架澄清：目标 / 数据 / 口径 / 方法约束 / 交付物 / 验收标准。
- 论文复现类需求额外做"可复现性预评估"：数据是否公开、有无原始代码、材料是否可得、统计是否披露 → 决定复现深度（完全复现 / 分层复现 / 仅趋势验证）。
- 输出一份简短的《需求分析备忘》，明确"做什么 / 不做什么 / 风险"。

### 阶段 2 — 数据体检（Data Audit）
- 运行 `python scripts/data_audit.py <data.csv>`（支持 CSV/TSV）。
- 检查：行列数、列类型、缺失率、唯一值、数值分布（min/median/max）、重复行、可疑异常值（IQR）。
- 输出体检报告（Markdown/CSV），据此决定清洗与分析方法；有问题的列先处理再分析。

### 阶段 3 — 方法选择与执行（Method Selection & Execution）
- 按 `references/method-decision-table.md` 根据"数据类型 × 研究问题"选方法：
  - 组学：RNA-seq → 标准化 → 差异表达（含多重检验校正）→ 富集 → 网络。
  - 表型/数量性状：多环境 BLUP、方差分析、混合模型、GWAS/QTL（若领域相关，配合领域 skill）。
  - 通用统计：t 检验 / ANOVA / 相关 / 回归 / 非参数方法的选择条件见决策表。
- 显式处理多重检验（BH-FDR）、效应量与置信区间，不只报 P 值。

### 阶段 4 — 出版级可视化（Publication-quality Visualization）
- 图表类型按数据维度与期刊规范选，规范见 `references/visualization-standards.md`。
- 用 `scripts/plot_publication.py` 生成：分组柱状图（带误差棒）、散点+回归、箱线图、热图、折线图；输出 PNG（300 dpi）+ SVG（矢量）。
- 配色用色盲友好方案（Okabe-Ito / seaborn colorblind），不靠颜色单独区分信息，字体与字号达期刊要求。

### 阶段 5 — 复现与验证交付（Reproducibility & Validation）
- 用 `references/reproducibility-checklist.md` 逐项核对：随机种子、版本、参数、数据字典、分析脚本、环境说明。
- 论文复现类须做可靠性验证：正交方法交叉、多重检验稳健性、功效/样本量评估、因果 vs 相关辨析。
- 交付物打包：分析报告 + 图 + 表 + 脚本 + 复现清单 + README。

## 何时用哪个资源

- 需求不清 / 论文复现范围界定 → `references/requirements-framework.md`
- 选统计方法 / 组学分析链 → `references/method-decision-table.md`
- 作图规范 / 检查图表是否达标 → `references/visualization-standards.md`
- 交付前复现性自检 → `references/reproducibility-checklist.md`
- 数据体检 → 运行 `scripts/data_audit.py`
- 出出版级图 → 运行 `scripts/plot_publication.py`
- 图注与配色模板 → `assets/templates/`

## 脚本用法

```bash
# 数据体检
python scripts/data_audit.py data.csv [--json audit.json]

# 出版级作图（读 CSV，按 --kind 选图型）
python scripts/plot_publication.py data.csv --kind bar     --x group --y value --out fig.png
python scripts/plot_publication.py data.csv --kind scatter --x x --y y --out fig.svg
python scripts/plot_publication.py data.csv --kind box     --x group --y value --out fig.png
python scripts/plot_publication.py data.csv --kind heatmap --matrix --out fig.png

# 所有脚本 --help 查看完整参数；脚本会打印所用库版本与随机种子
```

## 使用原则

- 与领域 skill 协作：涉及具体领域（如水稻 NUE）时，用本 skill 做通用流程与可视化，领域知识调用对应领域 skill，不重复造轮子。
- 不虚构数据、DOI、数值；无原始代码时如实标注并降级为分层复现。
- 每次交付都要能回答："这个结论/这张图，别人能否用同样的数据和参数重做出来？"
