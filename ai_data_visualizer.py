#!/usr/bin/env python3
"""
AI Data Visualizer
------------------
Turns numbers into beautiful terminal charts — no external libraries needed.
Supports bar charts, line charts and histograms, with automatic scaling,
summary statistics (min, max, mean, median) and CSV file input.

Usage:
    python ai_data_visualizer.py --demo                  # demo charts
    python ai_data_visualizer.py --values 10,25,8,40     # bar chart of values
    python ai_data_visualizer.py data.csv                # chart a CSV column
    python ai_data_visualizer.py data.csv --column Sales --type line
"""

import argparse
import csv
import statistics
import sys


def bar_chart(labels, values, width=40, title="Bar Chart"):
    if not values:
        print("No data to chart.")
        return
    max_val = max(values) or 1
    label_w = max(len(str(l)) for l in labels)
    print(f"\n{title}")
    print("-" * (label_w + width + 12))
    for label, value in zip(labels, values):
        bar_len = int(value / max_val * width)
        bar = "█" * bar_len
        print(f"{str(label):>{label_w}} | {bar} {value:g}")


def line_chart(values, height=12, title="Line Chart"):
    if not values:
        print("No data to chart.")
        return
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    print(f"\n{title}  (min={lo:g}, max={hi:g})")
    for row in range(height, -1, -1):
        threshold = lo + span * row / height
        line = ""
        for v in values:
            level = int((v - lo) / span * height)
            line += "●" if level == row else ("│" if level > row else " ")
        print(f"{threshold:>8.1f} {line}")
    print(" " * 9 + "└" + "─" * len(values))


def histogram(values, bins=8, title="Histogram"):
    if not values:
        print("No data to chart.")
        return
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    counts = [0] * bins
    for v in values:
        idx = min(int((v - lo) / span * bins), bins - 1)
        counts[idx] += 1
    labels = [f"{lo + span * i / bins:.0f}-{lo + span * (i + 1) / bins:.0f}" for i in range(bins)]
    bar_chart(labels, counts, title=title)


def stats(values):
    print("\nSummary statistics:")
    print(f"  Count : {len(values)}")
    print(f"  Min   : {min(values):g}")
    print(f"  Max   : {max(values):g}")
    print(f"  Mean  : {statistics.mean(values):.2f}")
    print(f"  Median: {statistics.median(values):.2f}")
    if len(values) > 1:
        print(f"  StdDev: {statistics.stdev(values):.2f}")


def read_csv(path, column=None):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("CSV has no header row")
        col = column or reader.fieldnames[-1]
        if col not in reader.fieldnames:
            raise ValueError(f"Column '{col}' not found. Available: {reader.fieldnames}")
        label_col = reader.fieldnames[0]
        labels, values = [], []
        for row in reader:
            try:
                values.append(float(row[col]))
                labels.append(row[label_col])
            except (TypeError, ValueError):
                continue
        return labels, values, col


def demo():
    print("=" * 60)
    print("AI DATA VISUALIZER — DEMO")
    print("=" * 60)
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    sales = [42, 65, 38, 80, 57, 92]
    bar_chart(months, sales, title="Monthly Sales (bar)")
    line_chart(sales, title="Monthly Sales (line)")
    scores = [55, 62, 71, 71, 78, 83, 83, 88, 90, 92, 95, 60, 74, 81, 87]
    histogram(scores, bins=6, title="Student Scores (histogram)")
    stats(sales)


def main():
    parser = argparse.ArgumentParser(description="Terminal data visualizer in pure Python")
    parser.add_argument("csv", nargs="?", help="CSV file to visualize")
    parser.add_argument("--column", help="numeric column name (default: last column)")
    parser.add_argument("--values", help="comma-separated numbers, e.g. 10,25,8,40")
    parser.add_argument("--type", choices=["bar", "line", "histogram"], default="bar")
    parser.add_argument("--demo", action="store_true", help="show demo charts")
    args = parser.parse_args()

    if args.demo:
        demo()
        return

    if args.values:
        try:
            values = [float(v) for v in args.values.split(",") if v.strip()]
        except ValueError:
            print("Invalid --values: use comma-separated numbers.")
            sys.exit(1)
        labels = [str(i + 1) for i in range(len(values))]
        title = "Your Data"
    elif args.csv:
        try:
            labels, values, col = read_csv(args.csv, args.column)
        except (FileNotFoundError, ValueError) as e:
            print(f"Error: {e}")
            sys.exit(1)
        title = f"{col} from {args.csv}"
    else:
        parser.print_help()
        return

    if args.type == "bar":
        bar_chart(labels, values, title=title)
    elif args.type == "line":
        line_chart(values, title=title)
    else:
        histogram(values, title=title)
    stats(values)


if __name__ == "__main__":
    main()
