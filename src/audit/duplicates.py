"""
duplicates.py
=============

Production-grade duplicate detection utilities for image datasets.

Features
--------
- Exact duplicate detection using MD5
- Near duplicate detection using Perceptual Hash (pHash)
- BK-Tree implementation for efficient Hamming distance search
- Progress bars
- Logging
- Type hints
"""

from __future__ import annotations

import hashlib
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import imagehash
import numpy as np
import pandas as pd
from PIL import Image
from tqdm import tqdm

# -----------------------------------------------------------------------------
# Logging
# -----------------------------------------------------------------------------

logger = logging.getLogger(__name__)

if not logger.handlers:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

# -----------------------------------------------------------------------------
# Supported image extensions
# -----------------------------------------------------------------------------

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".tif",
    ".tiff",
    ".webp",
}

# -----------------------------------------------------------------------------
# BK Tree Node
# -----------------------------------------------------------------------------


@dataclass
class BKNode:
    """
    Node used by BK-Tree.
    """

    hash_value: imagehash.ImageHash
    index: int
    children: Dict[int, "BKNode"] = field(default_factory=dict)


# -----------------------------------------------------------------------------
# BK Tree
# -----------------------------------------------------------------------------


class BKTree:
    """
    BK-tree for fast Hamming-distance nearest-neighbor search.
    """

    def __init__(self):

        self.root: Optional[BKNode] = None

    # -----------------------------------------------------------------

    def add(
        self,
        hash_value: imagehash.ImageHash,
        index: int,
    ) -> None:

        node = BKNode(hash_value, index)

        if self.root is None:
            self.root = node
            return

        current = self.root

        while True:

            distance = current.hash_value - hash_value

            if distance not in current.children:
                current.children[distance] = node
                return

            current = current.children[distance]

    # -----------------------------------------------------------------

    def search(
        self,
        query_hash: imagehash.ImageHash,
        threshold: int,
    ) -> List[Tuple[int, int]]:

        results: List[Tuple[int, int]] = []

        self._search_recursive(
            node=self.root,
            query_hash=query_hash,
            threshold=threshold,
            results=results,
        )

        return results

    # -----------------------------------------------------------------

    def _search_recursive(
        self,
        node: Optional[BKNode],
        query_hash: imagehash.ImageHash,
        threshold: int,
        results: List[Tuple[int, int]],
    ) -> None:

        if node is None:
            return

        distance = node.hash_value - query_hash

        if distance <= threshold:
            results.append((node.index, distance))

        lower = distance - threshold
        upper = distance + threshold

        for edge_distance, child in node.children.items():

            if lower <= edge_distance <= upper:

                self._search_recursive(
                    child,
                    query_hash,
                    threshold,
                    results,
                )


# -----------------------------------------------------------------------------
# Exact Hash (MD5)
# -----------------------------------------------------------------------------


def calculate_md5(
    filepath: str,
    chunk_size: int = 8192,
) -> str:
    """
    Compute MD5 checksum.

    Parameters
    ----------
    filepath : str

    chunk_size : int

    Returns
    -------
    str
    """

    md5 = hashlib.md5()

    with open(filepath, "rb") as file:

        while True:

            chunk = file.read(chunk_size)

            if not chunk:
                break

            md5.update(chunk)

    return md5.hexdigest()


# -----------------------------------------------------------------------------
# Perceptual Hash
# -----------------------------------------------------------------------------


def calculate_phash(
    filepath: str,
) -> Optional[imagehash.ImageHash]:
    """
    Compute perceptual hash.

    Returns
    -------
    ImageHash | None
    """

    try:

        with Image.open(filepath) as image:

            return imagehash.phash(image)

    except Exception as exc:

        logger.warning("Unable to hash %s (%s)", filepath, exc)

        return None


# -----------------------------------------------------------------------------
# Compute MD5 for entire dataframe
# -----------------------------------------------------------------------------


def compute_md5(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Compute MD5 checksum for every image.
    """

    logger.info("Computing MD5 hashes...")

    hashes = []

    for filepath in tqdm(df["filepath"], desc="MD5"):

        try:

            hashes.append(calculate_md5(filepath))

        except Exception:

            hashes.append(np.nan)

    output = df.copy()

    output["md5"] = hashes

    return output


# -----------------------------------------------------------------------------
# Compute pHash for entire dataframe
# -----------------------------------------------------------------------------


def compute_phash(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Compute perceptual hash for every image.
    """

    logger.info("Computing perceptual hashes...")

    hashes = []

    for filepath in tqdm(df["filepath"], desc="pHash"):

        hashes.append(
            calculate_phash(filepath)
        )

    output = df.copy()

    output["phash"] = hashes

    return output


# -----------------------------------------------------------------------------
# Build BK Tree
# -----------------------------------------------------------------------------


def build_bk_tree(
    df: pd.DataFrame,
) -> BKTree:
    """
    Build BK-tree from pHash column.
    """

    logger.info("Building BK-tree...")

    tree = BKTree()

    for idx, phash in enumerate(df["phash"]):

        if phash is None:
            continue

        tree.add(
            hash_value=phash,
            index=idx,
        )

    logger.info("BK-tree created successfully.")

    return tree


# -----------------------------------------------------------------------------
# Exact duplicate detection
# -----------------------------------------------------------------------------


def find_exact_duplicates(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Return all exact duplicate images using MD5.
    """

    duplicates = (
        df.groupby("md5")
        .filter(lambda x: len(x) > 1)
        .sort_values("md5")
        .reset_index(drop=True)
    )

    logger.info(
        "Found %d exact duplicate images.",
        len(duplicates),
    )

    return duplicates

"""
duplicates.py
=============

Production-grade duplicate detection utilities for image datasets.

Features
--------
- Exact duplicate detection using MD5
- Near duplicate detection using Perceptual Hash (pHash)
- BK-Tree implementation for efficient Hamming distance search
- Progress bars
- Logging
- Type hints
"""

from __future__ import annotations

import hashlib
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import imagehash
import numpy as np
import pandas as pd
from PIL import Image
from tqdm import tqdm

# -----------------------------------------------------------------------------
# Logging
# -----------------------------------------------------------------------------

logger = logging.getLogger(__name__)

if not logger.handlers:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

# -----------------------------------------------------------------------------
# Supported image extensions
# -----------------------------------------------------------------------------

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".tif",
    ".tiff",
    ".webp",
}

# -----------------------------------------------------------------------------
# BK Tree Node
# -----------------------------------------------------------------------------


@dataclass
class BKNode:
    """
    Node used by BK-Tree.
    """

    hash_value: imagehash.ImageHash
    index: int
    children: Dict[int, "BKNode"] = field(default_factory=dict)


# -----------------------------------------------------------------------------
# BK Tree
# -----------------------------------------------------------------------------


class BKTree:
    """
    BK-tree for fast Hamming-distance nearest-neighbor search.
    """

    def __init__(self):

        self.root: Optional[BKNode] = None

    # -----------------------------------------------------------------

    def add(
        self,
        hash_value: imagehash.ImageHash,
        index: int,
    ) -> None:

        node = BKNode(hash_value, index)

        if self.root is None:
            self.root = node
            return

        current = self.root

        while True:

            distance = current.hash_value - hash_value

            if distance not in current.children:
                current.children[distance] = node
                return

            current = current.children[distance]

    # -----------------------------------------------------------------

    def search(
        self,
        query_hash: imagehash.ImageHash,
        threshold: int,
    ) -> List[Tuple[int, int]]:

        results: List[Tuple[int, int]] = []

        self._search_recursive(
            node=self.root,
            query_hash=query_hash,
            threshold=threshold,
            results=results,
        )

        return results

    # -----------------------------------------------------------------

    def _search_recursive(
        self,
        node: Optional[BKNode],
        query_hash: imagehash.ImageHash,
        threshold: int,
        results: List[Tuple[int, int]],
    ) -> None:

        if node is None:
            return

        distance = node.hash_value - query_hash

        if distance <= threshold:
            results.append((node.index, distance))

        lower = distance - threshold
        upper = distance + threshold

        for edge_distance, child in node.children.items():

            if lower <= edge_distance <= upper:

                self._search_recursive(
                    child,
                    query_hash,
                    threshold,
                    results,
                )


# -----------------------------------------------------------------------------
# Exact Hash (MD5)
# -----------------------------------------------------------------------------


def calculate_md5(
    filepath: str,
    chunk_size: int = 8192,
) -> str:
    """
    Compute MD5 checksum.

    Parameters
    ----------
    filepath : str

    chunk_size : int

    Returns
    -------
    str
    """

    md5 = hashlib.md5()

    with open(filepath, "rb") as file:

        while True:

            chunk = file.read(chunk_size)

            if not chunk:
                break

            md5.update(chunk)

    return md5.hexdigest()


# -----------------------------------------------------------------------------
# Perceptual Hash
# -----------------------------------------------------------------------------


def calculate_phash(
    filepath: str,
) -> Optional[imagehash.ImageHash]:
    """
    Compute perceptual hash.

    Returns
    -------
    ImageHash | None
    """

    try:

        with Image.open(filepath) as image:

            return imagehash.phash(image)

    except Exception as exc:

        logger.warning("Unable to hash %s (%s)", filepath, exc)

        return None


# -----------------------------------------------------------------------------
# Compute MD5 for entire dataframe
# -----------------------------------------------------------------------------


def compute_md5(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Compute MD5 checksum for every image.
    """

    logger.info("Computing MD5 hashes...")

    hashes = []

    for filepath in tqdm(df["filepath"], desc="MD5"):

        try:

            hashes.append(calculate_md5(filepath))

        except Exception:

            hashes.append(np.nan)

    output = df.copy()

    output["md5"] = hashes

    return output


# -----------------------------------------------------------------------------
# Compute pHash for entire dataframe
# -----------------------------------------------------------------------------


def compute_phash(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Compute perceptual hash for every image.
    """

    logger.info("Computing perceptual hashes...")

    hashes = []

    for filepath in tqdm(df["filepath"], desc="pHash"):

        hashes.append(
            calculate_phash(filepath)
        )

    output = df.copy()

    output["phash"] = hashes

    return output


# -----------------------------------------------------------------------------
# Build BK Tree
# -----------------------------------------------------------------------------


def build_bk_tree(
    df: pd.DataFrame,
) -> BKTree:
    """
    Build BK-tree from pHash column.
    """

    logger.info("Building BK-tree...")

    tree = BKTree()

    for idx, phash in enumerate(df["phash"]):

        if phash is None:
            continue

        tree.add(
            hash_value=phash,
            index=idx,
        )

    logger.info("BK-tree created successfully.")

    return tree


# -----------------------------------------------------------------------------
# Exact duplicate detection
# -----------------------------------------------------------------------------


def find_exact_duplicates(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Return all exact duplicate images using MD5.
    """

    duplicates = (
        df.groupby("md5")
        .filter(lambda x: len(x) > 1)
        .sort_values("md5")
        .reset_index(drop=True)
    )

    logger.info(
        "Found %d exact duplicate images.",
        len(duplicates),
    )

    return duplicates

detector = DuplicateDetector(threshold=5)
results = detector.run(dataset)