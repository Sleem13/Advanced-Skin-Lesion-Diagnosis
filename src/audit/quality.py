import cv2
import numpy as np
import pandas as pd
from tqdm import tqdm


def compute_quality_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute image quality metrics.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """

    brightness = []
    contrast = []
    blur_score = []

    red_mean = []
    green_mean = []
    blue_mean = []

    red_std = []
    green_std = []
    blue_std = []

    for filepath in tqdm(df["filepath"], desc="Quality Analysis"):

        try:

            image = cv2.imread(filepath)

            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

            brightness.append(gray.mean())

            contrast.append(gray.std())

            blur_score.append(
                cv2.Laplacian(gray, cv2.CV_64F).var()
            )

            red_mean.append(image[:, :, 0].mean())
            green_mean.append(image[:, :, 1].mean())
            blue_mean.append(image[:, :, 2].mean())

            red_std.append(image[:, :, 0].std())
            green_std.append(image[:, :, 1].std())
            blue_std.append(image[:, :, 2].std())

        except Exception:

            brightness.append(np.nan)
            contrast.append(np.nan)
            blur_score.append(np.nan)

            red_mean.append(np.nan)
            green_mean.append(np.nan)
            blue_mean.append(np.nan)

            red_std.append(np.nan)
            green_std.append(np.nan)
            blue_std.append(np.nan)

    df = df.copy()

    df["brightness"] = brightness
    df["contrast"] = contrast
    df["blur_score"] = blur_score

    df["red_mean"] = red_mean
    df["green_mean"] = green_mean
    df["blue_mean"] = blue_mean

    df["red_std"] = red_std
    df["green_std"] = green_std
    df["blue_std"] = blue_std

    return df