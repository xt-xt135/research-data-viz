#!/usr/bin/env python3
"""
¹⁵NO3- 吸收速率复算脚本
复现 Qin et al. 2026 Sci Adv (DOI: 10.1126/sciadv.aeh1492) 材料与方法中的公式：

    15N uptake = 120 * δ * N% * DW * Rstd
                 -----------------------------------------
                 14.007 * (1 + Rstd*(1+δ/1000)) * (1 + Rstd)

其中：
    δ    : 同位素比质谱给出的 δ 值（‰·min^-1）
    N%   : 植株氮含量百分数（如 2.5 表示 2.5%）
    DW   : 根干重（mg 或 g，需与输出单位保持一致）
    Rstd : 大气 N2 的 15N/14N 比值，标准值 0.0036765（文献常用 0.00366~0.00368）

注意：论文未公开逐株 δ/N%/DW 原始值，本脚本提供公式的忠实实现与验算，
      用户需填入自己的实测值或由图中 digitize 的数值才能复现论文结果。

用法:
    python n15_uptake.py --demo
    python n15_uptake.py data/n15_example.csv -o results/n15_out.csv
    python n15_uptake.py --delta 5.2 --npercent 2.5 --dw 0.12
"""

import argparse
import csv
import math
import sys

RSTD_DEFAULT = 0.0036765   # 大气 N2 的 15N/14N 比（标准值）
ATOMIC_MASS_N = 14.007     # 氮原子量（论文公式给定）


def n15_uptake(delta, n_percent, dw, rstd=RSTD_DEFAULT):
    """按论文公式计算 15N 吸收速率。

    参数:
        delta     : δ 值 (‰·min^-1)
        n_percent : 氮含量百分数 (%，如 2.5)
        dw        : 根干重 (单位与期望输出一致)
        rstd      : 大气 N2 15N/14N 比
    返回:
        float: 15N 吸收速率
    """
    if rstd <= 0 or atomic_guard(atom_mass=ATOMIC_MASS_N):
        raise ValueError("rstd 必须为正，原子量必须非零")
    numerator = 120.0 * delta * n_percent * dw * rstd
    denominator = ATOMIC_MASS_N * (1.0 + rstd * (1.0 + delta / 1000.0)) * (1.0 + rstd)
    if denominator == 0:
        raise ZeroDivisionError("分母为零，请检查输入")
    return numerator / denominator


def atomic_guard(atom_mass):
    return atom_mass == 0


def demo():
    """用一组示例参数验算公式，打印逐步过程。"""
    delta, n_pct, dw = 5.2, 2.5, 0.12
    print("=== 15N 吸收速率公式验算（演示数据，非论文真实值）===")
    print(f"δ = {delta} ‰/min,  N% = {n_pct}%,  DW = {dw} g,  Rstd = {RSTD_DEFAULT}")
    num = 120.0 * delta * n_pct * dw * RSTD_DEFAULT
    den = ATOMIC_MASS_N * (1 + RSTD_DEFAULT * (1 + delta / 1000.0)) * (1 + RSTD_DEFAULT)
    print(f"分子 = 120 * {delta} * {n_pct} * {dw} * {RSTD_DEFAULT} = {num:.8f}")
    print(f"分母 = 14.007 * (1 + {RSTD_DEFAULT}*(1+{delta}/1000)) * (1+{RSTD_DEFAULT}) = {den:.8f}")
    print(f"15N uptake = {num/den:.8f} (单位随 DW 而定)")
    print(f"函数返回值 = {n15_uptake(delta, n_pct, dw):.8f}")
    print("提示：替换为实测值即可复现论文 Figure 2B/3B 等 15NO3- 吸收速率。")


def process_csv(infile, outfile):
    required = {"delta", "n_percent", "dw"}
    rows_out = []
    with open(infile, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = required - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"[错误] CSV 缺少列: {missing}；需要列: delta,n_percent,dw (+可选 sample,rstd)")
        for i, row in enumerate(reader, 1):
            try:
                delta = float(row["delta"])
                n_pct = float(row["n_percent"])
                dw = float(row["dw"])
                rstd = float(row["rstd"]) if row.get("rstd") else RSTD_DEFAULT
            except ValueError:
                sys.exit(f"[错误] 第 {i} 行含非数值，已跳过整行")
            up = n15_uptake(delta, n_pct, dw, rstd)
            out = dict(row)
            out["n15_uptake"] = f"{up:.8f}"
            rows_out.append(out)

    fieldnames = list(rows_out[0].keys()) if rows_out else ["sample", "delta", "n_percent", "dw", "rstd", "n15_uptake"]
    with open(outfile, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows_out)
    print(f"[完成] 写出 {len(rows_out)} 行到 {outfile}")


def main():
    p = argparse.ArgumentParser(description="复现论文 15NO3- 吸收速率公式")
    p.add_argument("csv", nargs="?", help="输入 CSV（列: delta,n_percent,dw[,sample,rstd]）")
    p.add_argument("-o", "--out", default="results/n15_out.csv", help="输出 CSV")
    p.add_argument("--demo", action="store_true", help="演示模式：验算公式")
    p.add_argument("--delta", type=float, help="单个 δ 值")
    p.add_argument("--npercent", type=float, dest="n_percent", help="单个 N%% 值")
    p.add_argument("--dw", type=float, help="单个根干重")
    p.add_argument("--rstd", type=float, default=RSTD_DEFAULT, help=f"Rstd，默认 {RSTD_DEFAULT}")
    args = p.parse_args()

    if args.demo:
        demo()
    elif all(v is not None for v in (args.delta, args.n_percent, args.dw)):
        print(f"15N uptake = {n15_uptake(args.delta, args.n_percent, args.dw, args.rstd):.8f}")
    elif args.csv:
        process_csv(args.csv, args.out)
    else:
        p.print_help()


if __name__ == "__main__":
    main()
