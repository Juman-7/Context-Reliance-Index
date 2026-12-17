# Tumor Reliance Index — Reproducibility Package

Code and artifacts for the paper *The Tumor Reliance Index: Auditing
Class-Informative Context Over-Reliance in Brain Tumor MRI Classifiers*.

## Verify every number in the paper (2 minutes, no training)

    pip install -r requirements.txt
    python scripts/verify_results.py

Expected final line: `TOTAL: <N>/<N> PASS`

## What is in this repo

    artifacts/splits/         frozen split CSVs (MD5 pinned)
    artifacts/predictions/    per-slice prediction pickles (75 files)
    artifacts/weights/        trained models (for boundary + K analyses)
    reproducibility/          verified_numbers.json + run_manifest.json
    scripts/verify_results.py the verification script
    src/tri/                  TRI implementation
    paper/tables, figures/    exported tables and figures
    docs/                     reproducibility notes

## Data (not shipped; public links)

- Figshare brain-tumor MRI: https://figshare.com/articles/dataset/1512427
- HAM10000: https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000

## Frozen splits

    Figshare  MD5 9ef7f04f9dd587c597f2a3c3c1df6264
    HAM10000  MD5 e6c6a56c1602b7fd9ab0ab00a8c754a0

## Citation

    Das, J., Akando, M.H., Iqbal, M.S. (2026).
    The Tumor Reliance Index: Auditing Class-Informative Context
    Over-Reliance in Brain Tumor MRI Classifiers.
