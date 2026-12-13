"""Small statistics helpers shared by the evaluation notebooks (kappa, macro-F1, bootstrap).

Bootstrap is done with weights: each bootstrap replicate gives every review a count (how many times it
was drawn), so a replicate is just a weighted confusion matrix. This is fast and exact.
"""
import numpy as np

K = 3  # classes: 0 negative, 1 neutral, 2 positive


def cm_counts(y, p, w=None, k=K):
    """Confusion matrix (rows = reference, columns = prediction), optionally weighted."""
    y, p = np.asarray(y), np.asarray(p)
    return np.bincount(y * k + p, weights=w, minlength=k * k).reshape(k, k).astype(float)


def f1_per_class(cm):
    tp, rows, cols = np.diag(cm), cm.sum(1), cm.sum(0)
    den = rows + cols
    return np.divide(2 * tp, den, out=np.zeros_like(tp), where=den > 0)


def macro_f1(y, p, w=None):
    return f1_per_class(cm_counts(y, p, w)).mean()


def accuracy(y, p, w=None):
    cm = cm_counts(y, p, w)
    return np.trace(cm) / cm.sum()


def kappa_from_cm(cm):
    """Cohen's kappa from a (possibly weighted) confusion matrix."""
    n = cm.sum()
    po = np.trace(cm) / n
    pe = (cm.sum(1) * cm.sum(0)).sum() / n**2
    return (po - pe) / (1 - pe) if pe < 1 else np.nan


def landis_koch(k):
    for lim, name in [(0, "poor"), (0.2, "slight"), (0.4, "fair"), (0.6, "moderate"), (0.8, "substantial"), (1.01, "almost perfect")]:
        if k <= lim:
            return name
    return "almost perfect"


def cluster_boot_weights(groups, n_boot=1000, seed=42):
    """(n_boot, n_rows) weights: whole groups (e.g. products) are resampled with replacement."""
    rng = np.random.default_rng(seed)
    _, inv = np.unique(np.asarray(groups), return_inverse=True)
    g = inv.max() + 1
    out = np.empty((n_boot, len(inv)), dtype="float32")
    for b in range(n_boot):
        out[b] = np.bincount(rng.integers(0, g, g), minlength=g)[inv]
    return out


def strat_boot_weights(strata, n_boot=1000, seed=42):
    """(n_boot, n_rows) weights: rows are resampled with replacement inside each stratum."""
    rng = np.random.default_rng(seed)
    strata = np.asarray(strata)
    out = np.zeros((n_boot, len(strata)), dtype="float32")
    for s in np.unique(strata):
        idx = np.where(strata == s)[0]
        for b in range(n_boot):
            out[b, idx] = np.bincount(rng.integers(0, len(idx), len(idx)), minlength=len(idx))
    return out


def ci95(values):
    lo, hi = np.percentile(values, [2.5, 97.5])
    return float(lo), float(hi)


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    d = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return float(c - h), float(c + h)
