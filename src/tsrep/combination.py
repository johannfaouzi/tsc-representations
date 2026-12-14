"""Calibrated probabilities and their combination (the output side of the study).

Following PULSAR (Cabello and Kulik, 2025), each classifier's scores are calibrated with
a sigmoid (Platt) fitted on out-of-fold scores from an internal cross-validation on the
training set; calibrated probabilities are then averaged. The classifier used at test
time is the one fitted on the whole training set, so its standalone accuracy is
unchanged.

Scores are the decision function for ridge (one column per class, a single column for
two classes), class probabilities for extra trees, and a compressed log posterior,
``-log(1 - log p)``, for Naive Bayes, whose probabilities are almost always 0 or 1 with
thousands of correlated features (the transform is monotone, so the calibration keeps
the classifier's ranking of classes).
"""

from __future__ import annotations

import numpy as np
from sklearn.linear_model import LogisticRegression

from .classifiers import is_naive_bayes, make_classifier
from .validation import make_folds

__all__ = ["scores", "calibrated_proba", "average"]


def scores(clf, Z: np.ndarray, classes: np.ndarray) -> np.ndarray:
    """Class scores aligned to ``classes`` (n_cases x n_classes).

    Classes absent from the classifier's training data (possible in a small fold) get
    the lowest score of their row.
    """
    if is_naive_bayes(clf):
        raw = -np.log1p(-clf.predict_log_proba(Z))
    elif hasattr(clf, "predict_proba"):  # a ridge pipeline has none
        raw = clf.predict_proba(Z)
    else:
        raw = clf.decision_function(Z)
        if raw.ndim == 1:  # two classes: the score of the second one
            raw = np.column_stack([-raw, raw])
    out = np.full((len(Z), len(classes)), np.nan)
    idx = np.searchsorted(classes, clf.classes_)
    out[:, idx] = raw
    low = np.nanmin(out, axis=1, keepdims=True)
    return np.where(np.isnan(out), low, out)


def _fit_sigmoids(S: np.ndarray, y: np.ndarray, classes: np.ndarray) -> list:
    """One Platt sigmoid per class (one-vs-rest) on out-of-fold scores."""
    models = []
    for j, c in enumerate(classes):
        target = (y == c).astype(int)
        if target.min() == target.max():  # constant: no sigmoid can be fitted
            models.append(float(target[0]))
            continue
        models.append(LogisticRegression(C=1e4, max_iter=1000).fit(S[:, j:j + 1], target))
    return models


def _apply_sigmoids(models: list, S: np.ndarray) -> np.ndarray:
    P = np.column_stack([np.full(len(S), m) if isinstance(m, float)
                         else m.predict_proba(S[:, j:j + 1])[:, 1]
                         for j, m in enumerate(models)])
    if P.shape[1] == 2:  # two classes: calibrate the second, as scikit-learn does
        P[:, 0] = 1.0 - P[:, 1]
    total = P.sum(axis=1, keepdims=True)
    return np.where(total > 0, P / np.where(total > 0, total, 1), 1.0 / P.shape[1])


def calibrated_proba(clf_name: str, fitted, Ztr: np.ndarray, ytr: np.ndarray,
                     Zte: np.ndarray, seed: int,
                     n_folds: int = 3) -> tuple[np.ndarray, np.ndarray]:
    """Calibrated test probabilities of a classifier fitted on the whole training set.

    The sigmoids are fitted on out-of-fold scores of the same classifier refitted on
    ``n_folds`` folds of the training set. Returns the calibrated test probabilities and
    the out-of-fold training scores (for stacking); columns follow ``np.unique(ytr)``.
    """
    classes = np.unique(ytr)
    oof = np.zeros((len(ytr), len(classes)))
    for tr, va in make_folds(ytr, n_folds, seed):
        clf = make_classifier(clf_name, random_state=seed).fit(Ztr[tr], ytr[tr])
        oof[va] = scores(clf, Ztr[va], classes)
    test = _apply_sigmoids(_fit_sigmoids(oof, ytr, classes), scores(fitted, Zte, classes))
    return test, oof


def average(probas: list[np.ndarray]) -> np.ndarray:
    return np.mean(probas, axis=0)
