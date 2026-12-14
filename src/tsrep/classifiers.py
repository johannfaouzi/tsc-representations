"""Downstream classifiers fitted on the extracted features.

Each algorithm's own default is the primary classifier: a ridge classifier with internal
cross-validation over the regularisation strength (MultiRocket and KG-MTP: standardised
features; Hydra, RDST and WEASEL 2.0: the settings of aeon's classifiers, see
``make_classifier``) or extremely randomised trees (QUANT: 200 trees, entropy, 10% of
features per split). The other classifiers serve as robustness checks
and, on the output side, as members of ensembles: an added representation may help one
classifier and not another.

Naive Bayes comes in the variant that fits each algorithm's features: multinomial for
WEASEL 2.0's word counts, mixed for RDST (multinomial on the shapelet occurrence counts,
Gaussian on the distances and positions), Gaussian elsewhere (Hydra and KG-MTP on their
rescaled counts).
"""

from __future__ import annotations

import numpy as np
from scipy.special import logsumexp
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.linear_model import RidgeClassifierCV
from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler

__all__ = ["CLASSIFIERS", "RIDGE_CLASSIFIERS", "make_classifier", "MixedNB",
           "is_naive_bayes"]

CLASSIFIERS = ("ridge", "ridge_weasel", "ridge_rdst", "ridge_hydra", "extratrees",
               "extratrees50", "gaussiannb", "multinomialnb", "mixednb_rdst", "naivebayes")
RIDGE_CLASSIFIERS = ("ridge", "ridge_weasel", "ridge_rdst", "ridge_hydra")


def _non_negative(X):
    return np.clip(X, 0, None)


class MixedNB(ClassifierMixin, BaseEstimator):
    """Naive Bayes with a multinomial model on count columns and a Gaussian one on the rest.

    Under Naive Bayes' independence assumption, the joint log-likelihood of a case is the
    sum of the two models' joint log-likelihoods minus the class log prior, which both
    include. Count columns are those with ``index % count_period == count_offset``;
    RDST's layout (minimum distance, position of the minimum, occurrence count per
    shapelet) gives ``count_period=3, count_offset=2``.
    """

    def __init__(self, count_period: int = 3, count_offset: int = 2, alpha: float = 1.0):
        self.count_period = count_period
        self.count_offset = count_offset
        self.alpha = alpha

    def _split(self, X):
        X = np.asarray(X)
        counts = np.arange(X.shape[1]) % self.count_period == self.count_offset
        return X[:, ~counts], np.clip(X[:, counts], 0, None)

    def fit(self, X, y):
        Xg, Xm = self._split(X)
        self.gaussian_ = GaussianNB().fit(Xg, y)
        self.multinomial_ = MultinomialNB(alpha=self.alpha).fit(Xm, y)
        self.classes_ = self.gaussian_.classes_
        return self

    def predict_joint_log_proba(self, X):
        Xg, Xm = self._split(X)
        return (self.gaussian_.predict_joint_log_proba(Xg)
                + self.multinomial_.predict_joint_log_proba(Xm)
                - np.log(self.gaussian_.class_prior_))

    def predict_log_proba(self, X):
        jll = self.predict_joint_log_proba(X)
        return jll - logsumexp(jll, axis=1, keepdims=True)

    def predict_proba(self, X):
        return np.exp(self.predict_log_proba(X))

    def predict(self, X):
        return self.classes_[np.argmax(self.predict_joint_log_proba(X), axis=1)]


def _float32(X):
    X = X.toarray() if hasattr(X, "toarray") else np.asarray(X)
    return X.astype(np.float32, copy=False)


def is_naive_bayes(clf) -> bool:
    final = clf.steps[-1][1] if hasattr(clf, "steps") else clf
    return isinstance(final, GaussianNB | MultinomialNB | MixedNB)


def make_classifier(name: str, random_state: int = 0, n_jobs: int = 1):
    if name == "ridge":
        return make_pipeline(
            StandardScaler(),
            RidgeClassifierCV(alphas=np.logspace(-3, 3, 10)),
        )
    if name == "ridge_weasel":
        # aeon's WEASEL_V2 classifier (aeon 0.6 to 1.6): word counts cast to float32,
        # no standardization, and a ridge classifier with alpha in 10^-1..10^5.
        return make_pipeline(
            FunctionTransformer(_float32),
            RidgeClassifierCV(alphas=np.logspace(-1, 5, 10)),
        )
    if name == "ridge_rdst":
        # aeon's RDSTClassifier (aeon 0.6 to 1.6): standardized features and a ridge
        # classifier with 20 values of alpha in 10^-4..10^4.
        return make_pipeline(
            StandardScaler(),
            RidgeClassifierCV(alphas=np.logspace(-4, 4, 20)),
        )
    if name == "ridge_hydra":
        # aeon's HydraClassifier (aeon 0.6 to 1.6): the features are already scaled by
        # Hydra's sparse scaler inside the core (float32), so no further
        # standardization, and a ridge classifier with alpha in 10^-3..10^3.
        return make_pipeline(
            FunctionTransformer(_float32),
            RidgeClassifierCV(alphas=np.logspace(-3, 3, 10)),
        )
    if name == "extratrees":
        return ExtraTreesClassifier(
            n_estimators=200,
            criterion="entropy",
            max_features=0.1,
            random_state=random_state,
            n_jobs=n_jobs,
        )
    if name == "extratrees50":
        # PULSAR's extra trees (Cabello and Kulik, 2025): 50 trees, 10% of the features
        # per split; the split criterion follows QUANT's.
        return ExtraTreesClassifier(
            n_estimators=50,
            criterion="entropy",
            max_features=0.1,
            random_state=random_state,
            n_jobs=n_jobs,
        )
    if name in ("gaussiannb", "naivebayes"):
        return GaussianNB()
    if name == "multinomialnb":
        # Word counts (WEASEL 2.0); clipping only guards against stray negatives.
        return make_pipeline(FunctionTransformer(_non_negative), MultinomialNB(alpha=1.0))
    if name == "mixednb_rdst":
        return MixedNB(count_period=3, count_offset=2)
    raise KeyError(f"unknown classifier {name!r}; available: {CLASSIFIERS}")
