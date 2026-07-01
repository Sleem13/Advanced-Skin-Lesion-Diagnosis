"""
report.py
=========

Generate dataset audit reports.

Author: Selim
Project:
Advanced Skin Lesion Diagnosis with Explainable AI
"""

from pathlib import Path
from datetime import datetime

import pandas as pd

def build_audit_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate a summary table describing the dataset.
    """

    summary = {

        "Metric": [

            "Total Images",
            "Classes",
            "Corrupted Images",
            "Exact Duplicate Images",
            "Average Width",
            "Average Height",
            "Average Brightness",
            "Average Contrast",
            "Average Blur Score",
            "Average File Size (MB)",

        ],

        "Value": [

            len(df),

            df["class"].nunique(),

            (df["mode"] == "Corrupted").sum(),

            df["md5"].duplicated().sum()
            if "md5" in df.columns else 0,

            round(df["width"].mean(), 2),

            round(df["height"].mean(), 2),

            round(df["brightness"].mean(), 2),

            round(df["contrast"].mean(), 2),

            round(df["blur_score"].mean(), 2),

            round(df["filesize_mb"].mean(), 3),

        ]
    }

    return pd.DataFrame(summary)

def save_summary_csv(
    summary_df: pd.DataFrame,
    output_dir,
):

    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    summary_df.to_csv(
        output_dir / "audit_summary.csv",
        index=False,
    )


def generate_markdown_report(
    summary_df: pd.DataFrame,
    output_dir,
):
    """
    Generate a Markdown report summarizing the audit.
    """

    output_dir = Path(output_dir)

    report_path = output_dir / "audit_report.md"

    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("# Dataset Audit Report\n\n")

        file.write(
            f"Generated: {datetime.now()}\n\n"
        )

        file.write("## Dataset Summary\n\n")

        file.write("| Metric | Value |\n")
        file.write("|--------|------:|\n")

        for _, row in summary_df.iterrows():

            file.write(
                f"| {row['Metric']} | {row['Value']} |\n"
            )

        file.write("\n")

        file.write("## Notes\n\n")

        file.write("- Dataset inspected automatically.\n")
        file.write("- Duplicate detection completed.\n")
        file.write("- Image quality metrics calculated.\n")
        file.write("- Resolution statistics computed.\n")
        file.write("- Ready for preprocessing.\n")


def export_class_distribution(
    df,
    output_dir,
):

    output_dir = Path(output_dir)

    counts = (

        df["class"]

        .value_counts()

        .rename_axis("Class")

        .reset_index(name="Images")

    )

    counts["Percentage"] = (

        counts["Images"]

        / counts["Images"].sum()

        * 100

    ).round(2)

    counts.to_csv(

        output_dir / "class_distribution.csv",

        index=False,

    )

    return counts

def export_resolution_statistics(
    df,
    output_dir,
):

    stats = (

        df[

            [

                "width",

                "height",

                "aspect_ratio"

            ]

        ]

        .describe()

    )

    stats.to_csv(

        Path(output_dir)

        / "resolution_statistics.csv"

    )

    return stats  

def export_quality_statistics(
    df,
    output_dir,
):

    stats = (

        df[

            [

                "brightness",

                "contrast",

                "blur_score"

            ]

        ]

        .describe()

    )

    stats.to_csv(

        Path(output_dir)

        / "quality_statistics.csv"

    )

    return stats


def print_dataset_overview(
    df,
):

    print("=" * 60)

    print("DATASET OVERVIEW")

    print("=" * 60)

    print(f"Images        : {len(df):,}")

    print(f"Classes       : {df['class'].nunique()}")

    print(f"Formats       : {df['extension'].nunique()}")

    print(
        f"Average Width : {df['width'].mean():.1f}"
    )

    print(
        f"Average Height: {df['height'].mean():.1f}"
    )

    print(
        f"Brightness    : {df['brightness'].mean():.2f}"
    )

    print(
        f"Blur Score    : {df['blur_score'].mean():.2f}"
    )

    print("=" * 60)



def generate_full_report(
    df,
    output_dir,
):
    """
    Generate every report automatically.
    """

    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    summary = build_audit_summary(df)

    save_summary_csv(
        summary,
        output_dir,
    )

    generate_markdown_report(
        summary,
        output_dir,
    )

    export_class_distribution(
        df,
        output_dir,
    )

    export_resolution_statistics(
        df,
        output_dir,
    )

    export_quality_statistics(
        df,
        output_dir,
    )

    print_dataset_overview(df)

    print("\nAudit completed successfully.")

    
        