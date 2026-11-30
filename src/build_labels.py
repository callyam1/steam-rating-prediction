"""Build the target variable (rating_label) from the raw Steam reviews.

The Steam Dataset 2025 does not ship a ready-made rating label, so this script
creates one. It reads the individual user reviews in data/reviews.csv, counts
the positive (voted_up) and total reviews per game, and applies a 4-class
labelling rule adapted from Steam's own review-score system:

    Very Positive   : >= 80% positive AND >= 50 reviews
    Mostly Positive : >= 70% positive
    Mixed           : 40-69% positive
    Mostly Negative : <  40% positive

The rules are checked in that order, so a game that is >= 80% positive but has
fewer than 50 reviews becomes "Mostly Positive".

Output: data/review_labels.csv with columns
    appid, positive_count, total_count, positive_pct, rating_label

Usage (from the project root):
    python src/build_labels.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REVIEWS_PATH = PROJECT_ROOT / "data" / "reviews.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "review_labels.csv"

# reviews.csv is large (about 1 million rows plus full review text), so we only
# read the two columns we need, in chunks, to keep memory use low.
CHUNK_SIZE = 200_000


def to_bool(series: pd.Series) -> pd.Series:
    """Convert voted_up to True/False whether it was saved as bool, 1/0 or text."""
    if series.dtype == bool:
        return series
    text = series.astype(str).str.strip().str.lower()
    return text.isin(["true", "t", "1", "yes"])


def aggregate_reviews(path: Path) -> pd.DataFrame:
    """Count positive and total reviews per appid."""
    partial_counts = []
    for chunk in pd.read_csv(path, usecols=["appid", "voted_up"], chunksize=CHUNK_SIZE):
        chunk["voted_up"] = to_bool(chunk["voted_up"])
        partial_counts.append(
            chunk.groupby("appid")["voted_up"].agg(positive_count="sum", total_count="count")
        )
    # A game's reviews can be split across chunks, so add the partial counts together.
    counts = pd.concat(partial_counts).groupby(level=0).sum()
    return counts.reset_index()


def assign_labels(counts: pd.DataFrame) -> pd.DataFrame:
    """Add positive_pct and the 4-class rating_label."""
    labels = counts.copy()
    labels["positive_pct"] = labels["positive_count"] / labels["total_count"] * 100
    conditions = [
        (labels["positive_pct"] >= 80) & (labels["total_count"] >= 50),
        labels["positive_pct"] >= 70,
        labels["positive_pct"] >= 40,
    ]
    labels["rating_label"] = np.select(
        conditions,
        ["Very Positive", "Mostly Positive", "Mixed"],
        default="Mostly Negative",
    )
    return labels[["appid", "positive_count", "total_count", "positive_pct", "rating_label"]]


def main() -> None:
    if not REVIEWS_PATH.exists():
        raise FileNotFoundError(
            f"Could not find {REVIEWS_PATH}. Download reviews.csv as described in data/README.md."
        )
    labels = assign_labels(aggregate_reviews(REVIEWS_PATH))
    labels.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(labels):,} labelled games to {OUTPUT_PATH}")
    print(labels["rating_label"].value_counts().to_string())


if __name__ == "__main__":
    main()
