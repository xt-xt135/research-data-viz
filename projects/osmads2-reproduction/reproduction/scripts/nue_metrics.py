#!/usr/bin/env python3
"""Compute rice nitrogen use efficiency (NUE) indices from phenotype tables.

Reads a CSV/TSV with columns for yield and plant nitrogen (and optionally
fertilizer N and dry matter), then computes AE, PE, RE, PFP, NUEg, NUEb, NPE.

Usage:
    python nue_metrics.py INPUT.csv --out result.csv
    python nue_metrics.py INPUT.csv --yield-col Y_N --n-col TN --n0-col TN0 \
        --yield0-col Y_0 --fert-col F --dry-col TD --dry0-col TD0

Column semantics:
    Y_N   : grain yield with N applied
    Y_0   : grain yield with no N applied
    F     : fertilizer N applied (same units as yield basis)
    N_N   : plant total N uptake with N applied
    N_0   : plant total N uptake with no N applied
    TN    : total plant N (used for NUEg / NUEb)
    TD    : total plant dry matter
    TN0   : total plant N in the zero-N control
    TD0   : total plant dry matter in the zero-N control

If the no-N reference columns are absent, only indices that need them are
skipped (values left empty). All indices are returned in a new CSV.
"""
import argparse
import csv
import sys


def safe_div(a, b):
    if a is None or b is None or b == 0:
        return ""
    return round(a / b, 6)


def to_float(value):
    if value is None or str(value).strip() == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


def compute(row, cols):
    def g(name):
        key = cols.get(name)
        return to_float(row.get(key)) if key else None

    y_n, y0 = g("yield"), g("yield0")
    n_n, n0 = g("n"), g("n0")
    f = g("fert")
    tn, tn0 = g("tn"), g("tn0")
    td, td0 = g("dry"), g("dry0")

    out = {}
    out["AE"] = safe_div(y_n - y0, f) if (y_n is not None and y0 is not None and f is not None) else ""
    out["PE"] = safe_div(y_n - y0, n_n - n0) if (y_n is not None and y0 is not None and n_n is not None and n0 is not None) else ""
    out["RE"] = safe_div(n_n - n0, f) if (n_n is not None and n0 is not None and f is not None) else ""
    out["PFP"] = safe_div(y_n, f) if (y_n is not None and f is not None) else ""
    out["NUEg"] = safe_div(y_n, tn) if (y_n is not None and tn is not None) else ""
    out["NUEb"] = safe_div(td, tn) if (td is not None and tn is not None) else ""
    out["NPE"] = safe_div(y_n - y0, tn - tn0) if (y_n is not None and y0 is not None and tn is not None and tn0 is not None) else ""
    return out


def main():
    p = argparse.ArgumentParser(description="Compute rice NUE indices from a phenotype CSV/TSV.")
    p.add_argument("input", help="Input CSV/TSV file")
    p.add_argument("--out", help="Output CSV path (default: stdout)")
    p.add_argument("--delimiter", default="auto", help="Input delimiter: auto, comma, tab (default: auto)")
    p.add_argument("--yield-col", default="Y_N", help="Column for yield with N")
    p.add_argument("--yield0-col", default="", help="Column for yield without N")
    p.add_argument("--fert-col", default="", help="Column for fertilizer N amount")
    p.add_argument("--n-col", default="", help="Column for plant N uptake with N")
    p.add_argument("--n0-col", default="", help="Column for plant N uptake without N")
    p.add_argument("--tn-col", default="TN", help="Column for total plant N")
    p.add_argument("--tn0-col", default="", help="Column for total plant N in zero-N control")
    p.add_argument("--dry-col", default="", help="Column for total plant dry matter")
    p.add_argument("--dry0-col", default="", help="Column for dry matter in zero-N control")
    args = p.parse_args()

    cols = {
        "yield": args.yield_col, "yield0": args.yield0_col, "fert": args.fert_col,
        "n": args.n_col, "n0": args.n0_col, "tn": args.tn_col, "tn0": args.tn0_col,
        "dry": args.dry_col, "dry0": args.dry0_col,
    }

    with open(args.input, newline="", encoding="utf-8-sig") as fh:
        sample = fh.read(2048)
        fh.seek(0)
        if args.delimiter == "auto":
            delim = "\t" if sample.count("\t") > sample.count(",") else ","
        else:
            delim = "\t" if args.delimiter == "tab" else ","
        reader = csv.DictReader(fh, delimiter=delim)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    metrics = ["AE", "PE", "RE", "PFP", "NUEg", "NUEb", "NPE"]
    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames + metrics, extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                merged = dict(row)
                merged.update(compute(row, cols))
                writer.writerow(merged)
        print(f"Wrote {len(rows)} rows to {args.out}", file=sys.stderr)
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames + metrics, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            merged = dict(row)
            merged.update(compute(row, cols))
            writer.writerow(merged)


if __name__ == "__main__":
    main()
