from pathlib import Path
import pandas as pd

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".tif",
    ".tiff",
    ".webp"
}


def discover_dataset(dataset_path: Path) -> pd.DataFrame:
    """
    Scan dataset directory and build a master dataframe.

    Parameters
    ----------
    dataset_path : Path
        Root directory containing one folder per class.

    Returns
    -------
    pd.DataFrame
        Master dataframe.
    """

    records = []

    class_folders = sorted(
        [folder for folder in dataset_path.iterdir() if folder.is_dir()]
    )

    for class_folder in class_folders:

        class_name = class_folder.name

        for image_path in class_folder.rglob("*"):

            if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue

            records.append(
                {
                    "filepath": str(image_path),
                    "filename": image_path.name,
                    "class": class_name,
                    "extension": image_path.suffix.lower(),
                    "filesize_mb": round(image_path.stat().st_size / (1024**2), 3),
                }
            )

    df = pd.DataFrame(records)

    return df