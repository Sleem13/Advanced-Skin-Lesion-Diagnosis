"""
visualization.py
================

Visualization utilities for dataset auditing.

Author: Selim
Project: Advanced Skin Lesion Diagnosis with Explainable AI
"""

from pathlib import Path
import random

import cv2
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px


# =============================================================================
# Global Theme
# =============================================================================

FIGSIZE = (12, 6)
DPI = 150


def set_plot_style():
    """Apply a consistent plotting style."""

    plt.style.use("ggplot")

    plt.rcParams.update({
        "figure.figsize": FIGSIZE,
        "figure.dpi": DPI,
        "axes.titlesize": 16,
        "axes.labelsize": 13,
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
        "legend.fontsize": 11,
    })

def plot_class_distribution(
    df: pd.DataFrame,
    save_path: str | None = None,
):
    """
    Plot class distribution.
    """

    counts = (
        df["class"]
        .value_counts()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    counts.plot(
        kind="bar",
        ax=ax,
    )

    ax.set_title("Images per Class")

    ax.set_xlabel("Class")

    ax.set_ylabel("Images")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path)

    plt.show()

def plot_class_pie(df):

    counts = df["class"].value_counts()

    fig = px.pie(
        values=counts.values,
        names=counts.index,
        title="Class Distribution"
    )

    fig.show()

def plot_resolution_distribution(df):

    fig, ax = plt.subplots()

    ax.hist(
        df["width"],
        bins=40,
        alpha=0.6,
        label="Width"
    )

    ax.hist(
        df["height"],
        bins=40,
        alpha=0.6,
        label="Height"
    )

    ax.legend()

    ax.set_title("Resolution Distribution")

    plt.tight_layout()

    plt.show()

def plot_aspect_ratio(df):

    plt.figure()

    plt.hist(
        df["aspect_ratio"],
        bins=50
    )

    plt.title("Aspect Ratio Distribution")

    plt.xlabel("Aspect Ratio")

    plt.tight_layout()

    plt.show()

def plot_brightness(df):

    plt.figure()

    plt.hist(
        df["brightness"],
        bins=50
    )

    plt.title("Brightness Distribution")

    plt.xlabel("Brightness")

    plt.tight_layout()

    plt.show()
    
def plot_brightness(df):

    plt.figure()

    plt.hist(
        df["brightness"],
        bins=50
    )

    plt.title("Brightness Distribution")

    plt.xlabel("Brightness")

    plt.tight_layout()

    plt.show()

def plot_blur(df):

    plt.figure()

    plt.hist(
        df["blur_score"],
        bins=50
    )

    plt.title("Blur Score Distribution")

    plt.xlabel("Variance of Laplacian")

    plt.tight_layout()

    plt.show()    

def plot_rgb_distribution(df):

    plt.figure()

    plt.hist(
        df["red_mean"],
        bins=40,
        alpha=0.5,
        label="Red"
    )

    plt.hist(
        df["green_mean"],
        bins=40,
        alpha=0.5,
        label="Green"
    )

    plt.hist(
        df["blue_mean"],
        bins=40,
        alpha=0.5,
        label="Blue"
    )

    plt.legend()

    plt.title("RGB Mean Distribution")

    plt.tight_layout()

    plt.show()

def plot_resolution_scatter(df):

    plt.figure(figsize=(8, 8))

    plt.scatter(
        df["width"],
        df["height"],
        alpha=0.3,
        s=8,
    )

    plt.xlabel("Width")

    plt.ylabel("Height")

    plt.title("Resolution Scatter")

    plt.tight_layout()

    plt.show()

def plot_correlation(df):

    numeric = df.select_dtypes(include=np.number)

    corr = numeric.corr()

    plt.figure(figsize=(10, 8))

    plt.imshow(
        corr,
        interpolation="nearest"
    )

    plt.xticks(
        range(len(corr.columns)),
        corr.columns,
        rotation=90
    )

    plt.yticks(
        range(len(corr.columns)),
        corr.columns
    )

    plt.colorbar()

    plt.title("Correlation Matrix")

    plt.tight_layout()

    plt.show()

def show_random_images(
    df,
    class_name,
    n=9,
):

    subset = df[
        df["class"] == class_name
    ]

    subset = subset.sample(
        min(n, len(subset)),
        random_state=42
    )

    fig, axes = plt.subplots(
        3,
        3,
        figsize=(9, 9)
    )

    for ax, (_, row) in zip(
        axes.ravel(),
        subset.iterrows()
    ):

        img = cv2.imread(row["filepath"])
        img = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )

        ax.imshow(img)

        ax.axis("off")

    plt.suptitle(class_name)

    plt.tight_layout()

    plt.show()


def save_figure(
    fig,
    output_dir,
    filename,
):

    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    fig.savefig(
        output_dir / filename,
        dpi=300,
        bbox_inches="tight"
    )

