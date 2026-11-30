# Data

The data files are **not** stored in this repository because they are large (the reviews file alone holds over
1 million reviews with full text). `.gitignore` excludes every `*.csv` file. Download them and place them in this
`data/` folder.

## Source

Fountain, D. (2025). *Steam Dataset 2025: Multi-Modal Gaming Analytics Platform* (Version 1.0.0) [Data set]. Zenodo.
https://doi.org/10.5281/zenodo.17266923

- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0). Reuse is allowed with attribution.
- **Accessed via:** a CSV export on Kaggle: `<ADD THE EXACT KAGGLE URL YOU DOWNLOADED FROM>`.
- **Documentation:** the dataset's data dictionary (`DATA_DICTIONARY.md` in the authors' GitHub repository,
  https://github.com/vintagedon/steam-dataset-2025) describes every column.

## Files needed

| File | Contents | Used for |
|---|---|---|
| `applications.csv` | One row per Steam application: type, price, release date, platforms, achievements, … | Features |
| `reviews.csv` | One row per sampled user review (`appid`, `voted_up`, review text, …) | Building the target label |
| `application_genres.csv` | Junction table: one row per (`appid`, `genre_id`) pair | Genre features |
| `genres.csv` | Genre lookup table (`id`, `name`) | Genre names |
| `review_labels.csv` | **Created by this project**, not downloaded. Run `python src/build_labels.py` | Target label |

## How the target label is built

`src/build_labels.py` counts the positive (`voted_up`) and total reviews per game in `reviews.csv` and assigns a
4-class label adapted from Steam's review-score system (rules checked in order):

| Label | Rule |
|---|---|
| Very Positive | ≥ 80 % positive **and** ≥ 50 reviews |
| Mostly Positive | ≥ 70 % positive |
| Mixed | 40–69 % positive |
| Mostly Negative | < 40 % positive |

Output: `review_labels.csv` with 117,311 labelled games (`appid, positive_count, total_count, positive_pct,
rating_label`).

## Important data notes

- **Reviews are a sample:** at most 100 reviews per game, so the label is a proxy for the real Steam rating.
- **Label-quality filter:** the final notebook keeps only games with **≥ 10 reviews** (24,594 games), because most
  labels in the full set are based on one or two reviews.
- **Prices** (`mat_initial_price`, `mat_final_price`) are stored **in cents** and in the **currency of the region the
  data was collected from** (`mat_currency`; about 60 % USD). They are not comparable across currencies, so the notebook
  only uses USD list prices (converted to dollars).
- **Personal data:** `reviews.csv` contains reviewers' Steam IDs. This project only uses `appid` and `voted_up` and
  never stores or analyses reviewer identities.
