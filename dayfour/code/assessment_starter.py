"""Week 13 Class 5 independent assessment. Finish TODOs without copying solutions.

Sample:
python code/assessment_starter.py --input data/synthetic_well_daily.csv --output-dir outputs
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # create files without a display
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

REQUIRED = {"date", "well_id", "oil_rate_bpd", "pressure_psi", "downtime_hours"}


def load_and_clean(input_file: Path) -> pd.DataFrame:
    """Return a clean, chronologically sorted DataFrame; preserve missing pressures."""
    # TODO 1: pd.read_csv(input_file). Use clear error for missing file.
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {input_file}")

    # TODO 2: detect missing REQUIRED columns; raise ValueError identifying them.
    missing_columns = REQUIRED - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # TODO 3: convert 'date' to datetime; reject invalid dates.
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    if df['date'].isnull().any():
        raise ValueError("Invalid dates found in column 'date'")

    # TODO 4: convert three numeric measurement columns using pd.to_numeric.
    df["oil_rate_bpd"] = pd.to_numeric(df["oil_rate_bpd"], errors="coerce")
    df["pressure_psi"] = pd.to_numeric(df["pressure_psi"], errors="coerce")
    df["downtime_hours"] = pd.to_numeric(df["downtime_hours"], errors="coerce")
    # TODO 5: handle missing pressure values honestly; validate oil rate and downtime.
    if df["pressure_psi"].isnull().any():
        print("Warning: Missing pressure values found.")
    if df["oil_rate_bpd"].isnull().any() or df["downtime_hours"].isnull().any():
        raise ValueError("Invalid values found in numeric columns")
    # TODO 6: sort by date and well_id, returning a new DataFrame.
    df = df.sort_values(["date", "well_id"])
    return df


def make_dashboard(df: pd.DataFrame, output_dir: Path) -> tuple[Path, Path]:
    """Create and save a 2x2 chart to PNG and PDF; return both paths."""
    # TODO 7: create output directory and 2x2 subplots.
    output_dir.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # TODO 8: plot oil_rate_bpd trend by well (time series).
    for well_id, well_data in df.groupby("well_id"):
        axes[0, 0].plot(well_data["date"], well_data["oil_rate_bpd"], marker="o", label=well_id)

    axes[0, 0].set_title("Oil Production Trend by Well")
    axes[0, 0].set_xlabel("Date")
    axes[0, 0].set_ylabel("Oil Rate (bpd)")
    axes[0, 0].legend(title="Well ID")
    axes[0, 0].tick_params(axis="x", rotation=45)
    axes[0, 0].grid(True)

    # TODO 9: plot pressure_psi trend by well on log y-axis (ignore NaN readings).
    for well_id, well_data in df.groupby("well_id"):
        axes[0, 1].plot(well_data["date"], well_data["pressure_psi"], marker="s", label=well_id)

    axes[0, 1].set_title("Pressure Trend by Well")
    axes[0, 1].set_xlabel("Date")
    axes[0, 1].set_ylabel("Pressure (psi)")
    axes[0, 1].legend(title="Well ID")
    axes[0, 1].tick_params(axis="x", rotation=45)
    axes[0, 1].set_yscale("log")
    axes[0, 1].grid(True)

    # TODO 10: chart downtime sum per well, with readable units.
    downtime_by_well = df.groupby("well_id")["downtime_hours"].sum()
    downtime_by_well.plot(kind="bar", ax=axes[1, 0])
    axes[1, 0].set_title("Total Downtime per Well")
    axes[1, 0].set_xlabel("Well ID")
    axes[1, 0].set_ylabel("Downtime (hours)")
    axes[1, 0].tick_params(axis="x", rotation=45)

    # TODO 11: heatmap of 3-column numeric correlation matrix.
    correlation_matrix = df[["oil_rate_bpd", "pressure_psi", "downtime_hours"]].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f", ax=axes[1, 1])
    axes[1, 1].set_title("Correlation Between Measurements")

    # TODO 12: add titles, axis units, date labels and SYNTHETIC heading.
    fig.suptitle("SYNTHETIC WELL OPERATIONS DASHBOARD", fontsize=16, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])

    # TODO 13: save well_health_dashboard.png/.pdf and close figure.
    png_path = output_dir / "well_health_dashboard.png"
    pdf_path = output_dir / "well_health_dashboard.pdf"
    fig.savefig(png_path, dpi=300, bbox_inches="tight")
    fig.savefig(pdf_path, bbox_inches="tight")
    plt.close(fig)
    return png_path, pdf_path

    raise NotImplementedError("Implement make_dashboard")


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic well operations dashboard")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    df = load_and_clean(args.input)
    files = make_dashboard(df, args.output_dir)
    print("Saved:", *files)


if __name__ == "__main__":
    main()
