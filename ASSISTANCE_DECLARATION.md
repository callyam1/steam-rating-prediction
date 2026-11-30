# Assistance Declaration
**Repository:** https://github.com/callyam1/steam-rating-prediction

## External data and code
- **Dataset:** Steam Dataset 2025 (Fountain, 2025), Zenodo, DOI 10.5281/zenodo.17266923, CC BY 4.0. Column meanings
  were checked against the dataset's published data dictionary.
- **Libraries:** pandas, NumPy, scikit-learn and matplotlib, used through their documented APIs. No code was copied
  from other projects. ✏️ *Add any tutorials, Stack Overflow answers or documentation examples you adapted.*

## Collaboration
✏️ *State whether you discussed the project with anyone (classmates, demonstrators) and what about, or write "None".*

## Generative AI and coding-assistant use

| Milestone | Tool | What it was used for |
|---|---|---|
| 2: Data & baseline | AI coding assistant Deepseek | Help writing the pandas merge code and the scikit-learn `ColumnTransformer` pipeline |
| 3: Model comparison | AI coding assistant Deepseek| Help with cross-validation code and fixing performance problems |
| 4: Final portfolio | Claude  | Helped write `src/build_labels.py` and polishing the final notebook`03_Final_Portfolio.ipynb`;

## How I verified the assisted work
- I ran the full workflow myself on the real data (Restart & Run All) and checked that every number in the report and
  video comes from my own run.
- I checked that `src/build_labels.py` reproduces my original `review_labels.csv` (117,311 games, same label counts).
- I read and can explain every cell of the final notebook, including the leakage controls, the label-quality filter,
  the tuning and the evaluation.

