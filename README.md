[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25341375.svg)](https://doi.org/10.5281/zenodo.25341375)

# Tumor Reliance Index (TRI) — Code and Reproducibility

This repository contains the code and experimental artifacts used in our paper:

**The Tumor Reliance Index: Auditing Class-Informative Context Over-Reliance in Brain Tumor MRI Classifiers**

**Authors:** Juman Das, Md. Hemel Akando, and Md. Shahid Iqbal (2026).

I created this repository to make it easier to check the experiments and reproduce the results reported in our paper. The trained predictions and other required experimental files are included, so the main results can be verified without training the models again. The verification script loads the saved predictions, recalculates the metrics, and compares them with the reported values.

## Quick verification

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the verification script:

```bash
python scripts/verify_results.py
```

If all checks pass, the final output should be:

```text
TOTAL: 18/18 PASS
```

The verification covers:

- MD5 checksums of the frozen data splits.
- Seed-level TRI means and standard deviations reported in Table 1.
- Per-class TRI values reported in Table 4.
- Bootstrap confidence intervals reported in Table 13.

The script checks the saved experimental results against the values recorded for the paper.

## Repository structure

```text
tri_repo/
│
├── artifacts/
│   ├── splits/          # Frozen data splits and MD5 checksums
│   ├── predictions/     # 150 saved prediction files
│   └── weights/         # Trained model weights (archived on Zenodo)
│
├── reproducibility/
│   ├── verified_numbers.json
│   └── run_manifest.json
│
├── scripts/
│   └── verify_results.py
│
├── src/
│   └── tri/              # TRI calculation and intervention code
│
├── paper/
│   ├── tables/           # Exported result tables
│   └── figures/          # Figures used in the paper
│
├── docs/                 # Additional reproducibility notes
│
├── requirements.txt
└── README.md
```

## Prediction files

The `artifacts/predictions/` directory contains 150 per-slice prediction files from the experiments. These files are organised into five-fold, three-seed runs.

The prediction files cover the following configurations:

### Figshare brain MRI — ResNet-18

- `full`
- `ctx_blank`
- `crop_box`
- `gate`
- `full_box` (stored in a separate folder)

This configuration contains 75 files: 60 files from the first four variants and 15 files from `full_box`.

### Figshare brain MRI — EfficientNet-B0

- `full`
- `ctx_blank`
- `crop_box`
- `gate`

This configuration contains 60 files.

### HAM10000 — ResNet-18

- `full`

This configuration contains 15 files.

Each configuration uses five folds and three random seeds. The filenames follow this format:

```text
<model>_fold<f>_seed<s>.pkl
```

The verification script reads 90 prediction files:

- Figshare ResNet-18: `full`, `gate`, and `full_box`
- Figshare EfficientNet-B0: `full` and `gate`
- HAM10000 ResNet-18: `full`

These files are used to verify the results reported in Tables 1, 4, and 13. The remaining prediction files are included for the other experimental comparisons and supplementary analyses, including donor matching and boundary sensitivity.

```markdown
## Weights

`artifacts/weights/` is not tracked in the git repository because of file
size. Trained model weights are available from the corresponding author on
request (see Contact section). They are needed only for the supplementary
boundary-sensitivity and donor-number experiments; they are **not**
required to run `scripts/verify_results.py`, which uses the 150 per-slice
prediction pickles already included in this repository.

```bash
python scripts/verify_results.py
```

Once the Zenodo record is published, the placeholder above should be replaced with the actual DOI.

## Datasets

This study uses two publicly available datasets. The original images are not included in this repository and must be downloaded separately from their respective sources.

### 1. Figshare brain tumour MRI

Dataset: [Figshare — Brain Tumor MRI](https://figshare.com/articles/dataset/1512427)

MD5 checksum for the frozen split file:

```text
9ef7f04f9dd587c597f2a3c3c1df6264
```

### 2. HAM10000

Dataset: [HAM10000 — Skin Cancer MNIST](https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000)

MD5 checksum for the frozen split file:

```text
e6c6a56c1602b7fd9ab0ab00a8c754a0
```

The frozen split files are included in `artifacts/splits/`. Their checksums are provided to help verify that the same data partitions used in our experiments are being used.

The original datasets are not redistributed in this repository. Please download them from the links above and follow the instructions in the documentation when reproducing the experiments.

## Reproducing the results

The main reported results can be checked directly using the saved predictions. The verification script recalculates the relevant metrics and compares them with the values recorded for the paper.

For supplementary experiments that require additional model inference, including boundary-sensitivity and donor-number analyses, the corresponding trained weights are available through the Zenodo archive.

Further details about the experimental setup, data splits, and verification procedure are provided in the `docs/` directory.

## Citation

If you use the TRI implementation or experimental materials in this repository, please cite our paper:

```text
Das, J., Akando, M. H., & Iqbal, M. S. (2026).
The Tumor Reliance Index: Auditing Class-Informative
Context Over-Reliance in Brain Tumor MRI Classifiers.
```

The repository release will also have a DOI through Zenodo. Please use the DOI provided by the Zenodo badge at the top of this repository when citing the code.

## Contact

If you have questions about the implementation, experimental setup, or verification of the reported results, please open an issue in this repository.
