# Tumor Reliance Index — reproducibility package

Code and artifacts to reproduce the numbers in *The Tumor Reliance Index:
Auditing Class-Informative Context Over-Reliance in Brain Tumor MRI
Classifiers* (Das, Akando, Iqbal, 2026).

This repo is here so that anyone — reviewers, readers, future students in
the lab — can check that the paper's numbers are real. You do not need
to retrain anything. The trained predictions are stored, and one script
recomputes every reported number from them.

## Quick check

    pip install -r requirements.txt
    python scripts/verify_results.py

Last line should say `TOTAL: 16/16 PASS`. If it doesn't, something went
wrong and please open an issue (or email me — see contact below).

## What's here

    artifacts/splits/         frozen split CSVs (MD5 pinned)
    artifacts/predictions/    75 per-slice prediction pickles
                              (3 seeds x 5 folds x 5 models across Figshare
                              ResNet-18, Figshare EfficientNet-B0, and HAM10000)
    artifacts/weights/        trained models (only needed for the supplementary
                              boundary-sensitivity and donor-number analyses)
    reproducibility/          verified_numbers.json + run_manifest.json
    scripts/verify_results.py the verification script
    src/tri/                  TRI and intervention code
    paper/tables/, figures/   exported tables and figures
    docs/                     longer notes on reproducibility

## Data

Two public datasets; neither is shipped here.

- Figshare brain-tumor MRI: https://figshare.com/articles/dataset/1512427
- HAM10000 skin lesions: https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000

The frozen splits are pinned by MD5:

    Figshare  9ef7f04f9dd587c597f2a3c3c1df6264
    HAM10000  e6c6a56c1602b7fd9ab0ab00a8c754a0

If you re-download either dataset and the MD5 of the split files still
matches, the paper's numbers are reproducible from your copy.

## Citation

    Das, J., Akando, M.H., Iqbal, M.S. (2026).
    The Tumor Reliance Index: Auditing Class-Informative Context
    Over-Reliance in Brain Tumor MRI Classifiers.

If you use the metric or the code, please also cite the DOI that Zenodo
mints for the release (see the badge at the top of the repo page).
