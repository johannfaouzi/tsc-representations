import numpy as np
import pytest

from tsrep.algorithms import ALGORITHMS, core_seed
from tsrep.arms import build_arms
from tsrep.data import stratified_resample


def test_arms_for_multirocket():
    arms = build_arms(ALGORITHMS["multirocket"], ["diff1", "hilbert", "fft_abs"],
                      ["raw", "raw_plus_each", "published", "all", "default_plus_each",
                       "default_minus_each"])
    names = [a.name for a in arms]
    assert names[:5] == ["raw", "raw+diff1", "raw+hilbert", "raw+fft_abs", "published"]
    assert "all" in names
    # default = raw+diff1, so default+hilbert and default+fft_abs, not default+diff1
    assert "default+hilbert" in names and "default+diff1" not in names
    # default minus diff1 equals raw only and is deduplicated
    assert "default-diff1" not in names
    assert next(a for a in arms if a.name == "published").is_published


def test_unknown_representation_or_group():
    with pytest.raises(KeyError):
        build_arms(ALGORITHMS["rdst"], ["nope"], ["raw"])
    with pytest.raises(ValueError):
        build_arms(ALGORITHMS["rdst"], [], ["nope"])


def test_core_seed_depends_on_name_not_position():
    assert core_seed(3, "raw") == core_seed(3, "raw")
    assert core_seed(3, "raw") != core_seed(3, "hilbert")
    assert core_seed(3, "raw") != core_seed(4, "raw")


def test_stratified_resample():
    rng = np.random.default_rng(0)
    Xtr, ytr = rng.normal(size=(20, 1, 8)), np.array([0] * 12 + [1] * 8)
    Xte, yte = rng.normal(size=(30, 1, 8)), np.array([0] * 10 + [1] * 20)
    same = stratified_resample(Xtr, ytr, Xte, yte, 0)
    assert same[0] is Xtr
    a = stratified_resample(Xtr, ytr, Xte, yte, 1)
    b = stratified_resample(Xtr, ytr, Xte, yte, 1)
    np.testing.assert_array_equal(a[0], b[0])
    assert np.bincount(a[1]).tolist() == [12, 8]
    assert len(a[1]) + len(a[3]) == 50
    pooled = np.concatenate([Xtr, Xte]).reshape(50, -1)
    got = np.concatenate([a[0], a[2]]).reshape(50, -1)
    assert sorted(map(tuple, pooled)) == sorted(map(tuple, got))


def test_additive_arms_and_placebo():
    from tsrep.arms import PLACEBO

    arms = build_arms(ALGORITHMS["rdst"], ["diff1", "hilbert"], ["raw", "additive"])
    by_name = {a.name: a for a in arms}
    assert set(by_name) == {"raw", "raw+diff1@add", "raw+hilbert@add",
                            f"raw+{PLACEBO}@add"}
    assert by_name["raw"].budget == "matched"
    assert all(a.budget == "additive" for n, a in by_name.items() if n != "raw")
    assert by_name[f"raw+{PLACEBO}@add"].representations == ("raw", PLACEBO)


def test_representation_copies_share_the_transform_not_the_seed():
    from tsrep.representations import get_representation

    X = np.random.default_rng(0).normal(size=(3, 1, 20))
    np.testing.assert_array_equal(get_representation("raw#2")(X), X)
    assert core_seed(0, "raw#2") != core_seed(0, "raw")


def test_additive_budget_gives_each_representation_the_full_budget():
    from tsrep.algorithms import RepresentationPipeline

    rng = np.random.default_rng(0)
    X, y = rng.normal(size=(12, 1, 40)), np.repeat([0, 1], 6)
    spec = ALGORITHMS["rdst"]
    matched = RepresentationPipeline(spec, ("raw", "raw#2"), budget_scale=0.01).fit(X, y)
    additive = RepresentationPipeline(spec, ("raw", "raw#2"), budget="additive",
                                      budget_scale=0.01).fit(X, y)
    raw_only = RepresentationPipeline(spec, ("raw",), budget_scale=0.01).fit(X, y)
    n_raw = raw_only.transform(X).shape[1]
    assert matched.transform(X).shape[1] == n_raw  # 150 shapelets split in two
    Z = additive.transform(X)
    assert Z.shape[1] == 2 * n_raw
    # the placebo copy is differently seeded, so its features differ from raw's
    assert not np.allclose(Z[:, :n_raw], Z[:, n_raw:])


def test_extra_candidates_and_group_budgets():
    arms = build_arms(ALGORITHMS["quant"], ["diff1", "haar"],
                      ["raw", "raw_plus_each", "all", "default_plus_each",
                       "default_minus_each"],
                      extra_candidates=["diff1_smooth"],
                      group_budgets={"default_plus_each": "native",
                                     "default_minus_each": "native"})
    by_name = {a.name: a for a in arms}
    assert "raw+diff1_smooth" in by_name  # extra candidate in raw_plus_each
    assert "diff1_smooth" not in by_name["all"].representations  # "all" stays shared
    # diff1_smooth is in QUANT's default, so it is not added to the default again
    assert set(n for n in by_name if n.startswith("default+")) == {
        "default+diff1@native", "default+haar@native"}
    assert by_name["default+haar@native"].budget == "native"
    assert by_name["default-fft_abs@native"].representations == (
        "raw", "diff1_smooth", "diff2")
    assert by_name["raw+diff1"].budget == "matched"
    with pytest.raises(ValueError):
        build_arms(ALGORITHMS["quant"], ["diff1"], ["published"],
                   group_budgets={"published": "native"})


def test_native_default_quant_equals_published():
    from aeon.datasets import load_unit_test

    from tsrep.algorithms import PublishedPipeline, RepresentationPipeline

    X, y = load_unit_test(split="train")
    X = X.astype(np.float64)
    spec = ALGORITHMS["quant"]
    a = PublishedPipeline(spec, random_state=0).fit(X, y).transform(X)
    b = RepresentationPipeline(spec, spec.default_representations, budget="native",
                               random_state=0).fit(X, y).transform(X)
    np.testing.assert_array_equal(np.sort(a, axis=1), np.sort(b, axis=1))


def test_algorithm_options_in_config(tmp_path):
    from tsrep.config import load_config

    (tmp_path / "configs").mkdir()
    cfg_file = tmp_path / "configs" / "c.toml"
    cfg_file.write_text('''
[experiment]
datasets = ["UnitTest"]
[representations]
candidates = ["diff1", "hilbert"]
[arms]
groups = ["raw", "raw_plus_each"]
[algorithms.quant]
extra_candidates = ["diff1_smooth"]
extra_groups = ["default_minus_each"]
group_budgets = { default_minus_each = "native" }
[algorithms.rdst.custom]
"raw+diff1+hilbert" = ["raw", "diff1", "hilbert"]
''')
    cfg = load_config(cfg_file)
    quant = [a.name for a in cfg.arms_for("quant")]
    rdst = [a.name for a in cfg.arms_for("rdst")]
    assert "raw+diff1_smooth" in quant and "default-diff2@native" in quant
    assert "raw+diff1_smooth" not in rdst and "raw+diff1+hilbert" in rdst
    cfg_file.write_text(cfg_file.read_text() + '\n[algorithms.hydra]\nextra = 1\n')
    with pytest.raises(ValueError):
        load_config(cfg_file)
