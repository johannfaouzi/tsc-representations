import numpy as np
import pandas as pd
import pytest

from tsrep.classifiers import make_classifier
from tsrep.combination import average, calibrated_proba, scores


@pytest.mark.parametrize("name", ["ridge", "ridge_weasel", "ridge_rdst", "ridge_hydra",
                                  "extratrees50"])
@pytest.mark.parametrize("k", [2, 4])
def test_calibrated_proba_is_a_distribution(name, k):
    rng = np.random.default_rng(k)
    y = np.repeat(np.arange(k), 15)
    Z = rng.normal(size=(len(y), 12))
    Z[:, 0] += y
    clf = make_classifier(name, random_state=0).fit(Z, y)
    P, _ = calibrated_proba(name, clf, Z, y, Z[:10], seed=0)
    assert P.shape == (10, k)
    np.testing.assert_allclose(P.sum(axis=1), 1)
    assert (P >= 0).all()


def test_scores_align_missing_classes():
    rng = np.random.default_rng(0)
    Z, y = rng.normal(size=(20, 4)), np.repeat([0, 2], 10)
    clf = make_classifier("ridge").fit(Z, y)
    S = scores(clf, Z[:3], np.array([0, 1, 2]))
    assert S.shape == (3, 3)
    assert (S[:, 1] <= S[:, [0, 2]].min(axis=1)).all()  # absent class: lowest score


def test_average():
    P = [np.array([[1.0, 0.0]]), np.array([[0.0, 1.0]])]
    np.testing.assert_allclose(average(P), [[0.5, 0.5]])


def test_run_task_output_side(tmp_path):
    from tsrep.config import ExperimentConfig, OutputOptions
    from tsrep.runner import list_tasks, run_task

    cfg = ExperimentConfig(name="o", datasets=["UnitTest"], resamples=[0],
                           algorithms={"multirocket": ["ridge", "extratrees50"]},
                           candidates=["hilbert"], arm_groups=["raw", "raw_plus_each"],
                           results_dir=tmp_path, budget_scale=0.05,
                           output=OutputOptions(calibration_folds=2))
    task = list_tasks(cfg)[0]
    df = pd.read_csv(run_task(cfg, task))
    assert (df["status"] == "ok").all()
    got = set(zip(df["arm"], df["classifier"], strict=True))
    assert got == {("raw", "ridge"), ("raw", "extratrees50"), ("raw", "ensemble"),
                   ("raw+hilbert", "ridge"), ("raw+hilbert", "extratrees50"),
                   ("raw+hilbert", "ensemble"), ("raw+hilbert", "blocks:ridge")}
    z = np.load(task.output_path(cfg.output_dir, kind="proba"))
    assert {"classes", "y_test", "y_train", "raw|ridge", "oof|raw|ridge",
            "raw+hilbert|block:hilbert|ridge"} <= set(z.files)
    assert z["oof|raw|ridge"].shape == (len(z["y_train"]), len(z["classes"]))
    assert z["raw|ridge"].shape == (len(z["y_test"]), len(z["classes"]))


def test_mixed_naive_bayes_adds_the_two_models():
    from sklearn.naive_bayes import GaussianNB, MultinomialNB

    from tsrep.classifiers import MixedNB

    rng = np.random.default_rng(0)
    y = np.repeat([0, 1, 2], 20)
    X = np.empty((60, 9))
    X[:, 0::3] = rng.normal(size=(60, 3)) + y[:, None]  # distances
    X[:, 1::3] = rng.integers(0, 50, size=(60, 3))  # positions
    X[:, 2::3] = rng.poisson(1 + y[:, None], size=(60, 3))  # occurrence counts
    nb = MixedNB().fit(X, y)
    g = GaussianNB().fit(X[:, np.arange(9) % 3 != 2], y)
    m = MultinomialNB().fit(X[:, 2::3], y)
    expected = (g.predict_joint_log_proba(X[:, np.arange(9) % 3 != 2])
                + m.predict_joint_log_proba(X[:, 2::3]) - np.log(g.class_prior_))
    np.testing.assert_allclose(nb.predict_joint_log_proba(X), expected)
    np.testing.assert_allclose(nb.predict_proba(X).sum(axis=1), 1)


def test_naive_bayes_calibration_is_not_saturated():
    rng = np.random.default_rng(0)
    y = np.repeat([0, 1], 40)
    Z = rng.normal(size=(80, 2000)) + 0.05 * y[:, None]  # many weak, redundant features
    clf = make_classifier("gaussiannb").fit(Z, y)
    assert np.isin(clf.predict_proba(Z[:20]).round(6), [0, 1]).mean() > 0.9  # saturated
    P, oof = calibrated_proba("gaussiannb", clf, Z, y, Z[:20], seed=0)
    assert ((P > 0.01) & (P < 0.99)).mean() > 0.5
    assert oof.shape == (80, 2)


def test_multinomial_naive_bayes_on_counts():
    rng = np.random.default_rng(1)
    y = np.repeat([0, 1], 30)
    Z = rng.poisson(1 + 2 * y[:, None] * (np.arange(20) < 5), size=(60, 20))
    clf = make_classifier("multinomialnb").fit(Z, y)
    assert (clf.predict(Z) == y).mean() >= 0.8
