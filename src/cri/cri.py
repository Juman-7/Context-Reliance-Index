"""Core CRI computations (numpy)."""

import numpy as np


def box_mask(B, size=256, margin=0.10):
    B = np.asarray(B, dtype=np.float32)
    w = B[:, 2] - B[:, 0]
    h = B[:, 3] - B[:, 1]
    x0 = B[:, 0] - margin * w
    x1 = B[:, 2] + margin * w
    y0 = B[:, 1] - margin * h
    y1 = B[:, 3] + margin * h
    t = (np.arange(size, dtype=np.float32) + 0.5) / size
    mx = (t[None, :] >= x0[:, None]) & (t[None, :] <= x1[:, None])
    my = (t[None, :] >= y0[:, None]) & (t[None, :] <= y1[:, None])
    return (my[:, :, None] & mx[:, None, :]).astype(np.float32)[:, None]


def min_box(B, min_side=0.06):
    B = np.asarray(B, dtype=np.float32)
    cx = (B[:, 0] + B[:, 2]) / 2
    cy = (B[:, 1] + B[:, 3]) / 2
    w = np.maximum(B[:, 2] - B[:, 0], min_side)
    h = np.maximum(B[:, 3] - B[:, 1], min_side)
    x0 = np.minimum(np.clip(cx - w / 2, 0, 1), 1 - w)
    y0 = np.minimum(np.clip(cy - h / 2, 0, 1), 1 - h)
    return np.stack([x0, y0, x0 + w, y0 + h], 1)


def iv_blank(x, B, margin=0.10):
    m = box_mask(B, x.shape[-1], margin)
    w = 1 - m
    n = np.maximum(w.sum((1, 2, 3), keepdims=True), 1)
    mu = (x * w).sum((1, 2, 3), keepdims=True) / n
    return x * (1 - m) + mu * m


def iv_swap_outside(x, B, D, BD, margin=0.0):
    m = box_mask(B, x.shape[-1], margin)
    De = iv_blank(D, BD, 0.10)
    return x * m + De * (1 - m)


def compute_tri_from_preds(P):
    """Per-slice and mean TRI from a prediction dict."""
    clean = np.asarray(P["clean"])
    fs = (np.asarray(P["swap_same_0.0"]) != clean[None]).mean(0)
    fd = (np.asarray(P["swap_diff_0.0"]) != clean[None]).mean(0)
    tri_i = fd - fs
    return float(tri_i.mean()), tri_i


def bootstrap_ci(tri_i, groups, n_boot=10000, seed=42):
    """Patient/lesion-grouped bootstrap 95% CI of mean TRI."""
    rng = np.random.default_rng(seed)
    ug, inv = np.unique(groups, return_inverse=True)
    members = [np.where(inv == i)[0] for i in range(len(ug))]
    boots = [float(tri_i[np.concatenate(
                [members[i] for i in rng.integers(0, len(ug), len(ug))])].mean())
             for _ in range(n_boot)]
    return float(tri_i.mean()), float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))
