# Reproducibility notes

## What verify_results.py checks

- Split CSV MD5s (Figshare, HAM10000) — 2 checks
- Table 1: seed-level TRI mean and SD for `full`, `gate`, `full_box` on
  ResNet-18, and `full`, `gate` on EfficientNet-B0 — 10 checks
- Table 4: per-class TRI (meningioma, glioma, pituitary) for full ResNet-18 — 3 checks
- Table 13: HAM10000 pooled TRI and its 95% bootstrap CI — 3 checks

Total: 18 checks. All values come from `artifacts/predictions/` and are
compared with the recorded values in `reproducibility/verified_numbers.json`.

## What is not covered by verify_results.py

The supplementary analyses (boundary-sensitivity, donor-number sensitivity,
donor-matching, and the test-set evaluation) require loading the trained
model weights and running forward passes. The weights are archived on
Zenodo (see Weights in README).

## Platform note

`artifacts/splits/*.csv` are stored verbatim via `.gitattributes`
(`*.csv -text`) so their MD5 checksums are identical on Windows, macOS and
Linux. Do not change line endings of these files.
