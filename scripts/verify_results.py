#!/usr/bin/env python3
import json, hashlib, pickle, sys
from pathlib import Path
import numpy as np

REPO  = Path(__file__).resolve().parent.parent
ART   = REPO / "artifacts"
NUM   = json.loads((REPO / "reproducibility/verified_numbers.json").read_text())
TOL   = 0.005
SEEDS = [42, 43, 44]
FOLDS = [0, 1, 2, 3, 4]
CLASSES = ["meningioma", "glioma", "pituitary"]

def _pkl(p): return pickle.load(open(p, "rb"))
def _tri(P):
    c = P["clean"]
    fs = (P["swap_same_0.0"] != c[None]).mean(0)
    fd = (P["swap_diff_0.0"] != c[None]).mean(0)
    return float((fd - fs).mean()), fd - fs
def _boot(tri, g, n=10000, seed=42):
    rng = np.random.default_rng(seed)
    ug, inv = np.unique(g, return_inverse=True)
    mem = [np.where(inv == i)[0] for i in range(len(ug))]
    b = [tri[np.concatenate([mem[i] for i in rng.integers(0, len(ug), len(ug))])].mean()
         for _ in range(n)]
    return float(tri.mean()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))

rows = []
def chk(name, exp, got):
    is_str = isinstance(exp, str) or isinstance(got, str)
    ok = (exp == got) if is_str else (abs(exp - got) <= TOL)
    rows.append((name, exp, got, "PASS" if ok else "FAIL", is_str))

# split MD5s
for key, path in [("split_figshare_md5", ART/"splits/figshare_splits_v2.csv"),
                  ("split_ham_md5",      ART/"splits/ham_splits_ham5.csv")]:
    chk(key, NUM[key], hashlib.md5(path.read_bytes()).hexdigest())

# Table 1
for tag, ck, m in [
    ("RN18_full",     ART/"predictions/ckpt_5fold_resnet",     "full"),
    ("RN18_gate",     ART/"predictions/ckpt_5fold_resnet",     "gate"),
    ("RN18_full_box", ART/"predictions/ckpt_5fold_full_box",   "full_box"),   # ← add this line
    ("EN_full",       ART/"predictions/ckpt_5fold_effnet",     "full"),
    ("EN_gate",       ART/"predictions/ckpt_5fold_effnet",     "gate"),
]:
    per_seed = []
    for s in SEEDS:
        vals = []
        for f in FOLDS:
            p = _pkl(ck / f"{m}_fold{f}_seed{s}.pkl")
            t, _ = _tri(p["PRED"][m]); vals.append(t)
        per_seed.append(np.mean(vals))
    per_seed = np.array(per_seed)
    chk(f"Table1 {tag} TRI mean", NUM[f"table1_{tag}_TRI_mean"], float(per_seed.mean()))
    chk(f"Table1 {tag} TRI SD",   NUM[f"table1_{tag}_TRI_sd"],   float(per_seed.std(ddof=1)))

# Table 4
tri_l, y_l = [], []
for s in SEEDS:
    for f in FOLDS:
        p = _pkl(ART/"predictions/ckpt_5fold_resnet"/f"full_fold{f}_seed{s}.pkl")
        _, tri_i = _tri(p["PRED"]["full"]); tri_l.append(tri_i); y_l.append(p["y_va"])
tri = np.concatenate(tri_l); y = np.concatenate(y_l)
for c, name in enumerate(CLASSES):
    chk(f"Table4 per-class {name}", NUM[f"table4_full_TRI_{name}"],
        float(tri[y == c].mean()))

# Table 13
ham_t, ham_g = [], []
for s in SEEDS:
    for f in FOLDS:
        p = _pkl(ART/"predictions/ckpt_ham"/f"resnet18_fold{f}_seed{s}.pkl")
        _, ti = _tri(p["PRED"]["resnet18"]); ham_t.append(ti); ham_g.append(p["g_va"])
ham_t = np.concatenate(ham_t); ham_g = np.concatenate(ham_g)
m, lo, hi = _boot(ham_t, ham_g)
chk("Table13 HAM TRI",      NUM["table13_ham_TRI"],         m)
chk("Table13 HAM CI low",   NUM["table13_ham_TRI_CI_low"],  lo)
chk("Table13 HAM CI high",  NUM["table13_ham_TRI_CI_high"], hi)

print()
print("=" * 78)
print("  TRI REPRODUCIBILITY VERIFICATION")
print("=" * 78)
print(f"  {'NAME':44s} {'EXPECTED':>13s} {'GOT':>13s}  VERDICT")
print("  " + "-" * 78)
n_pass = 0
for n, e, g, v, is_str in rows:
    if v == "PASS": n_pass += 1
    if is_str:
        print(f"  {n:44s} {'(hash)':>13s} {'(hash)':>13s}  {v}")
        if v == "FAIL":
            print(f"    expected: {e}")
            print(f"    got     : {g}")
    else:
        print(f"  {n:44s} {e:>13.4f} {g:>13.4f}  {v}")
print()
print(f"  TOTAL: {n_pass}/{len(rows)} PASS")
print("=" * 78)
sys.exit(0 if n_pass == len(rows) else 1)
