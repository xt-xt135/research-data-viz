#!/usr/bin/env python3
"""科研数据体检脚本：缺失、类型、分布、重复、异常值。

用法:
    python data_audit.py data.csv
    python data_audit.py data.tsv --json audit.json --no-md
    python data_audit.py data.csv --iqr 1.5

只依赖标准库 + pandas/numpy。输出简洁的 Markdown 报告（可选 JSON）。
"""

import argparse
import json
import sys

try:
    import pandas as pd
    import numpy as np
except ImportError:
    sys.exit("[错误] 需要 pandas 和 numpy：python -m pip install pandas numpy")


def audit(df, iqr_k=1.5):
    n, p = df.shape
    report = {
        "shape": {"rows": n, "cols": p},
        "columns": [],
        "duplicated_rows": int(df.duplicated().sum()),
        "total_cells": int(n * p),
        "missing_cells": int(df.isna().sum().sum()),
    }
    report["missing_rate_overall"] = round(
        report["missing_cells"] / report["total_cells"] * 100, 2
    ) if report["total_cells"] else 0.0

    for col in df.columns:
        s = df[col]
        entry = {
            "name": str(col),
            "dtype": str(s.dtype),
            "n_missing": int(s.isna().sum()),
            "missing_pct": round(s.isna().mean() * 100, 2),
            "n_unique": int(s.nunique(dropna=True)),
        }
        if pd.api.types.is_numeric_dtype(s):
            v = s.dropna()
            if len(v):
                q1, q3 = v.quantile(0.25), v.quantile(0.75)
                iqr = q3 - q1
                lo, hi = q1 - iqr_k * iqr, q3 + iqr_k * iqr
                entry.update({
                    "min": float(v.min()), "median": float(v.median()),
                    "max": float(v.max()), "mean": float(v.mean()),
                    "std": float(v.std(ddof=1)) if len(v) > 1 else 0.0,
                    "n_outliers_iqr": int(((v < lo) | (v > hi)).sum()),
                })
        else:
            vc = s.dropna().value_counts()
            entry["top_values"] = [
                {"value": str(k), "count": int(c)} for k, c in vc.head(5).items()
            ]
        report["columns"].append(entry)
    return report


def to_markdown(r):
    lines = [
        "# 数据体检报告",
        "",
        f"- 数据量：{r['shape']['rows']} 行 × {r['shape']['cols']} 列",
        f"- 重复行：{r['duplicated_rows']}",
        f"- 总缺失率：{r['missing_rate_overall']}%",
        "",
        "| 列 | 类型 | 缺失% | 唯一值 | min | median | max | IQR异常 |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for c in r["columns"]:
        num = all(k in c for k in ("min", "median", "max"))
        lines.append(
            "| {name} | {dtype} | {miss} | {uniq} | {mn} | {med} | {mx} | {out} |".format(
                name=c["name"], dtype=c["dtype"], miss=c["missing_pct"],
                uniq=c["n_unique"],
                mn=f"{c['min']:.3g}" if num else "-",
                med=f"{c['median']:.3g}" if num else "-",
                mx=f"{c['max']:.3g}" if num else "-",
                out=c.get("n_outliers_iqr", "-"),
            )
        )
    lines += ["", "## 提示", "",
              "- 缺失率高的列考虑剔除或插补；离群值结合业务判断，不机械删除。",
              "- 数值列的单位与口径请对照数据字典核实。"]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="科研数据体检：缺失/类型/分布/重复/异常")
    ap.add_argument("csv", help="输入 CSV/TSV")
    ap.add_argument("--sep", default=None, help="分隔符，默认按扩展名推断")
    ap.add_argument("--json", default=None, help="保存 JSON 报告")
    ap.add_argument("--no-md", action="store_true", help="不打印 Markdown 报告")
    ap.add_argument("--iqr", type=float, default=1.5, help="IQR 异常值系数，默认 1.5")
    args = ap.parse_args()

    sep = args.sep or ("\t" if args.csv.lower().endswith((".tsv", ".tab")) else ",")
    df = pd.read_csv(args.csv, sep=sep)
    r = audit(df, args.iqr)

    if not args.no_md:
        print(to_markdown(r))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=2)
        print(f"\n[已写出] {args.json}")
    print(f"\n[库版本] pandas={pd.__version__} numpy={np.__version__}")


if __name__ == "__main__":
    main()
