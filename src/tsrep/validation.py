"""Validation accuracy on the training set, for choosing an arm per dataset (Section 5.4).

Only the training set is used. How the score is computed depends on whether the
algorithm's transform uses the class labels:

- Label-free transforms (MultiRocket, Hydra, KG-MTP, QUANT): the features of the full
  training set are kept and only the classifier is cross-validated. For the ridge
  classifiers (``RIDGE_CLASSIFIERS``) this is
  exact leave-one-out at the regularisation strength the fitted classifier chose,
  computed in closed form; for the other classifiers, stratified k-fold.
- Label-dependent transforms (RDST: shapelet thresholds; WEASEL 2.0: chi-squared word
  selection): the whole pipeline, transform included, is refitted in each fold, so
  that no validation label reaches the features.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from sklearn.model_selection import KFold, StratifiedKFold

from .classifiers import make_classifier

__all__ = ["ridge_loo_accuracy", "classifier_cv_accuracy", "refit_cv_accuracy",
           "make_folds"]


def make_folds(y: np.ndarray, n_folds: int, seed: int):
    """Stratified folds when every class has at least two cases, else plain k-fold."""
    _, counts = np.unique(y, return_counts=True)
    k = int(min(n_folds, counts.min()))
    if k >= 2:
        return StratifiedKFold(k, shuffle=True, random_state=seed).split(
            np.zeros(len(y)), y)
    k = int(min(n_folds, len(y)))
    return KFold(k, shuffle=True, random_state=seed).split(np.zeros(len(y)))


def ridge_loo_accuracy(fitted, Z: np.ndarray, y: np.ndarray) -> float:
    """Exact leave-one-out accuracy of a fitted ridge pipeline (``RIDGE_CLASSIFIERS``).

    Uses the pipeline's fitted preprocessing steps (a scaler, or only a cast to float32)
    and the regularisation strength ``alpha_`` chosen
    by ``RidgeClassifierCV``, with an unpenalised intercept as in scikit-learn. With
    ``H`` the hat matrix (intercept included) and ``E`` the training residuals of the
    ±1-encoded targets, the leave-one-out decision values are ``Y - E / (1 - diag(H))``.
    """
    ridge = fitted[-1]
    X = np.asarray(fitted[:-1].transform(Z), dtype=np.float64)
    n, p = X.shape
    classes = ridge.classes_
    Y = np.where(y[:, None] == classes[None, :], 1.0, -1.0)
    if len(classes) == 2:
        Y = Y[:, 1:]  # binary: one column, positive class = classes[1]
    alpha = float(ridge.alpha_)
    Xc = X - X.mean(axis=0)
    Yc = Y - Y.mean(axis=0)
    if n <= p:
        K = Xc @ Xc.T
        K[np.diag_indices(n)] += alpha
        G = np.linalg.inv(K)
        E = alpha * (G @ Yc)                      # training residuals
        h = 1.0 / n + 1.0 - alpha * np.diag(G)    # diag of the hat matrix
    else:
        M = Xc.T @ Xc
        M[np.diag_indices(p)] += alpha
        B = np.linalg.solve(M, Xc.T)              # p x n
        E = Yc - Xc @ (B @ Yc)
        h = 1.0 / n + np.einsum("ij,ji->i", Xc, B)
    D = Y - E / (1.0 - h)[:, None]                # leave-one-out decision values
    if len(classes) == 2:
        pred = classes[(D[:, 0] > 0).astype(int)]
    else:
        pred = classes[D.argmax(axis=1)]
    return float(np.mean(pred == y))


def classifier_cv_accuracy(clf_name: str, Z: np.ndarray, y: np.ndarray, seed: int,
                           n_folds: int = 5) -> float:
    """k-fold accuracy of the classifier on fixed training features."""
    correct = 0
    for tr, va in make_folds(y, n_folds, seed):
        clf = make_classifier(clf_name, random_state=seed).fit(Z[tr], y[tr])
        correct += int(np.sum(clf.predict(Z[va]) == y[va]))
    return correct / len(y)


def refit_cv_accuracy(make_pipeline: Callable[[], object], clf_name: str,
                      X: np.ndarray, y: np.ndarray, seed: int, n_folds: int = 3) -> float:
    """k-fold accuracy with the transform refitted on each fold's training part."""
    correct = 0
    for tr, va in make_folds(y, n_folds, seed):
        pipe = make_pipeline()
        pipe.fit(X[tr], y[tr])
        clf = make_classifier(clf_name, random_state=seed).fit(pipe.transform(X[tr]), y[tr])
        correct += int(np.sum(clf.predict(pipe.transform(X[va])) == y[va]))
    return correct / len(y)
