import numpy as np
import pytest
from sklearn.linear_model import RidgeClassifier

from tsrep.classifiers import make_classifier
from tsrep.validation import classifier_cv_accuracy, make_folds, ridge_loo_accuracy


@pytest.mark.parametrize("name", ["ridge", "ridge_rdst", "ridge_hydra"])
@pytest.mark.parametrize("n,p,k", [(40, 200, 3), (60, 10, 2), (30, 30, 2), (50, 25, 4)])
def test_ridge_loo_matches_brute_force(n, p, k, name):
    rng = np.random.default_rng(n + p + k)
    Z = rng.normal(size=(n, p))
    y = rng.integers(0, k, n)
    Z[:, 0] += 0.8 * y
    clf = make_classifier(name).fit(Z, y)
    # leave-one-out keeps the fitted preprocessing, as the closed form
    X = np.asarray(clf[:-1].transform(Z), dtype=np.float64)
    alpha = clf[-1].alpha_
    brute = np.mean([
        RidgeClassifier(alpha=alpha).fit(np.delete(X, i, 0), np.delete(y, i))
        .predict(X[i:i + 1])[0] == y[i] for i in range(n)])
    assert ridge_loo_accuracy(clf, Z, y) == pytest.approx(brute)


def test_folds_fall_back_when_a_class_is_tiny():
    y = np.array([0] * 10 + [1])
    folds = list(make_folds(y, 5, seed=0))
    assert len(folds) == 5 and sorted(np.concatenate([va for _, va in folds])) == list(
        range(11))


def test_classifier_cv_accuracy_is_a_rate():
    rng = np.random.default_rng(0)
    Z, y = rng.normal(size=(30, 5)), np.repeat([0, 1, 2], 10)
    acc = classifier_cv_accuracy("extratrees", Z, y, seed=0, n_folds=5)
    assert 0 <= acc <= 1 and acc * 30 == pytest.approx(round(acc * 30))


def test_run_task_records_validation(tmp_path):
    import pandas as pd

    from tsrep.config import ExperimentConfig, ValidationOptions
    from tsrep.runner import list_tasks, run_task

    cfg = ExperimentConfig(name="v", datasets=["UnitTest"], resamples=[0],
                           algorithms={"quant": ["extratrees"], "rdst": ["ridge"],
                                       "multirocket": ["ridge"]},
                           candidates=["diff1"], arm_groups=["raw", "raw_plus_each"],
                           results_dir=tmp_path, budget_scale=0.05,
                           validation=ValidationOptions(folds=3, refit_folds=2))
    methods = {}
    for t in list_tasks(cfg):
        df = pd.read_csv(run_task(cfg, t))
        assert (df["status"] == "ok").all() and df["val_accuracy"].between(0, 1).all()
        methods[t.algorithm] = set(df["val_method"])
    assert methods == {"quant": {"classifier_3fold"}, "rdst": {"refit_2fold"},
                       "multirocket": {"ridge_loo"}}
