#!/usr/bin/env python3
"""Publication-quality figures from a CSV, with fixed reproducible defaults.

Defaults follow references/visualization-standards.md: >=300 dpi, Okabe-Ito
colorblind-safe palette, readable font sizes, PNG + SVG output, and printed
library versions / random seed for reproducibility.

Kinds:
    bar      -- grouped bar with error bars (--x group, --y value, optional --err)
    scatter  -- scatter with regression line, R2 and P (--x, --y)
    box      -- box plot with optional jittered points (--x, --y)
    line     -- line plot with optional error band (--x, --y, --err)
    heatmap  -- matrix heatmap with colorbar (--matrix, numeric columns)

Examples:
    python plot_publication.py data.csv --kind bar   --x group --y value --err sem --out fig.png
    python plot_publication.py data.csv --kind scatter --x x --y y --out fig.svg
    python plot_publication.py data.csv --kind heatmap --matrix --out fig.png
"""

import argparse
import sys

try:
    import numpy as np
    import pandas as pd
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError as e:
    sys.exit(f"[错误] 缺少依赖：{e}。请 python -m pip install matplotlib pandas numpy")

try:
    from scipy import stats
except ImportError:
    stats = None  # 回归用 numpy 兜底，P 值标注不可用
except Exception as e:
    sys.exit(f"[错误] 依赖加载失败：{e}。请 python -m pip install matplotlib pandas numpy scipy")

# Okabe-Ito colorblind-safe palette
PALETTE = ["#0072B2", "#E69F00", "#009E73", "#CC79A7",
           "#F0E442", "#D55E00", "#56B4E9", "#999999"]
SEED = 42


def style():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial"],
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.linewidth": 0.7,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "pdf.fonttype": 42,
    })


def save(fig, out):
    """Save to PNG (or SVG/PDF per extension) plus a companion SVG for raster."""
    fig.savefig(out)
    print(f"[已保存] {out}")
    if out.lower().endswith(".png"):
        svg = out.rsplit(".", 1)[0] + ".svg"
        fig.savefig(svg)
        print(f"[已保存矢量版] {svg}")
    plt.close(fig)


def plot_bar(df, args):
    grp = df[args.x].astype(str)
    vals = df[args.y].astype(float)
    means = df.groupby(args.x)[args.y].mean()
    orders = list(means.index)
    errors = None
    if args.err:
        errors = df.groupby(args.x)[args.err].mean().reindex(orders).values
    xpos = np.arange(len(orders))
    fig, ax = plt.subplots(figsize=(max(5, len(orders) * 0.9), 4.2))
    bars = ax.bar(xpos, means.values, yerr=errors, capsize=4,
                  color=PALETTE[:len(orders)], edgecolor="black", linewidth=0.5)
    # 个体点叠加，展示数据分布
    for i, g in enumerate(orders):
        xs = df[df[args.x] == g][args.y].dropna().values
        ax.scatter(np.full(len(xs), i) + np.random.uniform(-0.08, 0.08, len(xs)),
                   xs, color="black", s=8, alpha=0.6, zorder=3)
    ax.set_xticks(xpos)
    ax.set_xticklabels([str(o) for o in orders], rotation=args.rotate)
    ax.set_ylabel(args.ylab or args.y)
    if args.title:
        ax.set_title(args.title)
    ax.grid(axis="y", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)
    return fig


def plot_scatter(df, args):
    x = df[args.x].astype(float).values
    y = df[args.y].astype(float).values
    mask = ~(np.isnan(x) | np.isnan(y))
    x, y = x[mask], y[mask]
    fig, ax = plt.subplots(figsize=(4.8, 4.2))
    ax.scatter(x, y, color=PALETTE[0], edgecolor="black", linewidth=0.4, s=34, alpha=0.85)
    if len(x) > 2:
        if stats is not None:
            res = stats.linregress(x, y)
            slope, intercept, r2, pval = res.slope, res.intercept, res.rvalue ** 2, res.pvalue
            label = f"y={slope:.2f}x+{intercept:.2f}\n$R^2$={r2:.3f}, P={pval:.3g}"
        else:
            slope, intercept = np.polyfit(x, y, 1)
            yhat = slope * x + intercept
            ss_res = float(np.sum((y - yhat) ** 2))
            ss_tot = float(np.sum((y - y.mean()) ** 2))
            r2 = 1 - ss_res / ss_tot if ss_tot else float("nan")
            label = f"y={slope:.2f}x+{intercept:.2f}\n$R^2$={r2:.3f}, P=n/a (no scipy)"
        xs = np.linspace(x.min(), x.max(), 100)
        ax.plot(xs, intercept + slope * xs, color=PALETTE[5], linewidth=1.3, label=label)
        ax.legend(frameon=False, loc="best")
    ax.set_xlabel(args.xlab or args.x)
    ax.set_ylabel(args.ylab or args.y)
    if args.title:
        ax.set_title(args.title)
    ax.grid(linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)
    return fig


def plot_box(df, args):
    orders = list(df[args.x].astype(str).unique())
    data = [df[df[args.x].astype(str) == g][args.y].dropna().values for g in orders]
    fig, ax = plt.subplots(figsize=(max(5, len(orders) * 0.9), 4.2))
    bp = ax.boxplot(data, patch_artist=True, widths=0.55, showfliers=False)
    for i, patch in enumerate(bp["boxes"]):
        patch.set_facecolor(PALETTE[i % len(PALETTE)])
        patch.set_edgecolor("black")
        patch.set_linewidth(0.6)
    if args.jitter:
        for i, g in enumerate(orders):
            xs = df[df[args.x].astype(str) == g][args.y].dropna().values
            ax.scatter(np.full(len(xs), i + 1) + np.random.uniform(-0.1, 0.1, len(xs)),
                       xs, color="black", s=7, alpha=0.5, zorder=3)
    ax.set_xticks(range(1, len(orders) + 1))
    ax.set_xticklabels(orders, rotation=args.rotate)
    ax.set_ylabel(args.ylab or args.y)
    if args.title:
        ax.set_title(args.title)
    ax.grid(axis="y", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)
    return fig


def plot_line(df, args):
    xcol = args.x if args.x else df.columns[0]
    x = df[xcol].values
    y = df[args.y].astype(float).values
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    ax.plot(x, y, marker="o", markersize=4, color=PALETTE[0], linewidth=1.4)
    if args.err and args.err in df.columns:
        e = df[args.err].astype(float).values
        ax.fill_between(x, y - e, y + e, color=PALETTE[0], alpha=0.2, linewidth=0)
    ax.set_xlabel(args.xlab or xcol)
    ax.set_ylabel(args.ylab or args.y)
    if args.title:
        ax.set_title(args.title)
    ax.grid(linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)
    return fig


def plot_heatmap(df, args):
    mat = df.select_dtypes(include=[np.number])
    if mat.empty:
        sys.exit("[错误] --matrix 模式需要至少两列数值数据")
    fig, ax = plt.subplots(figsize=(max(5, mat.shape[1] * 0.75), max(4, mat.shape[0] * 0.5)))
    im = ax.imshow(mat.values, cmap="viridis", aspect="auto")
    ax.set_xticks(range(mat.shape[1]))
    ax.set_xticklabels(mat.columns, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(range(mat.shape[0]))
    if "index" in df.columns:
        ax.set_yticklabels(df["index"].astype(str), fontsize=8)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="value")
    if args.title:
        ax.set_title(args.title)
    return fig


def main():
    ap = argparse.ArgumentParser(description="出版级科研图表（PNG 300dpi + SVG）")
    ap.add_argument("csv", help="输入 CSV/TSV")
    ap.add_argument("--kind", choices=["bar", "scatter", "box", "line", "heatmap"], required=True)
    ap.add_argument("--x", help="分组/自变量列")
    ap.add_argument("--y", help="因变量列")
    ap.add_argument("--err", help="误差列（bar 的误差棒 / line 的误差带）")
    ap.add_argument("--matrix", action="store_true", help="heatmap 模式")
    ap.add_argument("--out", default="figure.png", help="输出文件（.png/.svg/.pdf）")
    ap.add_argument("--title", default=None)
    ap.add_argument("--xlab", default=None)
    ap.add_argument("--ylab", default=None)
    ap.add_argument("--rotate", type=int, default=0, help="x 轴标签旋转角度")
    ap.add_argument("--jitter", action="store_true", help="box 图叠加抖动点")
    args = ap.parse_args()

    np.random.seed(SEED)
    style()
    sep = "\t" if args.csv.lower().endswith((".tsv", ".tab")) else ","
    df = pd.read_csv(args.csv, sep=sep)

    funcs = {"bar": plot_bar, "scatter": plot_scatter, "box": plot_box,
             "line": plot_line, "heatmap": plot_heatmap}
    fig = funcs[args.kind](df, args)
    save(fig, args.out)
    if stats is not None:
        import scipy
        scipy_ver = scipy.__version__
    else:
        scipy_ver = "not installed (numpy fallback)"
    print(f"[可复现] seed={SEED} | matplotlib={matplotlib.__version__} "
          f"pandas={pd.__version__} numpy={np.__version__} scipy={scipy_ver}")
    print("[配色] Okabe-Ito 色盲友好方案；PNG 300 dpi + SVG 矢量")


if __name__ == "__main__":
    main()
