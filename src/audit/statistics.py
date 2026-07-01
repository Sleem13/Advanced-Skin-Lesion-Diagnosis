from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from tqdm import tqdm


def compute_image_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute image statistics for every image in the dataset.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
        Original dataframe enriched with image statistics.
    """

    widths = []
    heights = []
    channels = []
    modes = []
    aspect_ratios = []

    for filepath in tqdm(df["filepath"], desc="Analyzing Images"):

        try:

            with Image.open(filepath) as img:

                width, height = img.size

                mode = img.mode

                if mode == "RGB":
                    channel = 3

                elif mode == "RGBA":
                    channel = 4

                elif mode == "L":
                    channel = 1

                else:
                    channel = np.nan

                widths.append(width)

                heights.append(height)

                channels.append(channel)

                modes.append(mode)

                aspect_ratios.append(round(width / height, 3))

        except Exception:

            widths.append(np.nan)

            heights.append(np.nan)

            channels.append(np.nan)

            modes.append("Corrupted")

            aspect_ratios.append(np.nan)

    df = df.copy()

    df["width"] = widths
    df["height"] = heights
    df["channels"] = channels
    df["mode"] = modes
    df["aspect_ratio"] = aspect_ratios

    return df