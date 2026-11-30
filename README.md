# Steam Game Rating Prediction

CT4101 Machine Learning portfolio project (University of Galway).

**Question:** can a Steam game's store-page metadata (price, release year, platform support, genres, achievements,
app type) predict its user-review rating label: *Mostly Negative, Mixed, Mostly Positive* or *Very Positive*?

**Approach:** a 4-class classification problem on 24,594 games with at least 10 reviews. A Dummy baseline, Logistic
Regression, a Decision Tree, a Random Forest and Histogram Gradient Boosting are compared with stratified 5-fold
cross-validation (primary metric: Macro F1). The best model is tuned, tested once on a held-out test set, and analysed
with permutation importance, slice analysis and error analysis.

## Dataset

Fountain, D. (2025). *Steam Dataset 2025: Multi-Modal Gaming Analytics Platform* (Version 1.0.0) [Data set]. Zenodo.
https://doi.org/10.5281/zenodo.17266923. Licence: CC BY 4.0.

The data is **not** committed to this repository (size). See [`data/README.md`](data/README.md) for which files to
download, the licence and how the target label is built.

## Project structure

```
steam-rating-prediction/
├── README.md                     this file
├── requirements.txt              packages and versions
├── ASSISTANCE_DECLARATION.md     external code, AI and coding-assistant use
├── data/
│   └── README.md                 data source, licence, download and label instructions (CSVs go here, not tracked)
├── src/
│   └── build_labels.py           builds data/review_labels.csv from data/reviews.csv
├── notebooks/
│   ├── 01_Milestone2_Data_and_Baseline.ipynb   earlier milestone (kept for history)
│   ├── 02_Milestone3_Model_Comparison.ipynb    earlier milestone (kept for history)
│   └── 03_Final_Portfolio.ipynb                FINAL notebook: run this one
└── reports/
    ├── final_report_draft.md     report draft
    ├── video_script.md           demonstration video script
    └── figures/                  figures saved by the final notebook
```

## Setup

Tested with **Python 3.12.3** on Linux/macOS.

1. Clone the repository:
   ```bash
   git clone https://github.com/callyam1/steam-rating-prediction.git
   cd steam-rating-prediction
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   ```
3. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```

## How to run

1. Download `applications.csv`, `reviews.csv`, `application_genres.csv` and `genres.csv` (see `data/README.md`) and
   place them in `data/`.
2. Build the target labels (run once, from the project root):
   ```bash
   python src/build_labels.py
   ```
   This creates `data/review_labels.csv` (117,311 labelled games).
3. Start Jupyter and open `notebooks/03_Final_Portfolio.ipynb`:
   ```bash
   jupyter notebook
   ```
4. Choose **Kernel → Restart & Run All**. The run takes roughly 5–20 minutes depending on the machine (the grid
   search and permutation importance are the slowest steps). Figures are saved to `reports/figures/`.

The earlier milestone notebooks (`01_…`, `02_…`) are kept to show how the project developed. They use the older
setup (all labelled games, a pre-built `review_labels.csv`) and are superseded by `03_Final_Portfolio.ipynb`.
