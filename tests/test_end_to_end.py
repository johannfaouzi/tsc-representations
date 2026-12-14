from pathlib import Path

import pandas as pd

from tsrep.analysis import summarise
from tsrep.config import load_config
from tsrep.runner import list_tasks, run_experiment

CONFIG = """
[experiment]
name = "e2e"
datasets = ["UnitTest"]
resamples = [0, 1]
budget_scale = 0.05
results_dir = "{results}"

[representations]
candidates = ["diff1", "hilbert"]

[arms]
groups = ["raw", "raw_plus_each", "published"]

[algorithms.quant]
classifiers = ["extratrees", "ridge"]

[algorithms.rdst]
"""


def test_run_and_analyse(tmp_path: Path):
    cfg_dir = tmp_path / "configs"
    cfg_dir.mkdir()
    cfg_file = cfg_dir / "e2e.toml"
    cfg_file.write_text(CONFIG.format(results=tmp_path / "results"))
    cfg = load_config(cfg_file)
    assert len(list_tasks(cfg)) == 4
    run_experiment(cfg, verbose=False)
    df = pd.concat(pd.read_csv(f) for f in (cfg.output_dir / "raw").rglob("*.csv"))
    # 4 arms each (raw, raw+diff1, raw+hilbert, published); quant has 2 classifiers,
    # rdst 1; 2 resamples
    assert len(df) == 2 * (4 * 2 + 4 * 1)
    assert (df["status"] == "ok").all(), df.loc[df["status"] != "ok", "error"].tolist()
    out = summarise(cfg.output_dir)
    comp = pd.read_csv(out / "comparisons_accuracy.csv")
    assert {"raw+diff1", "raw+hilbert"} <= set(comp["arm"])
    assert (out / "summary.md").exists()
    # resuming skips finished tasks
    before = {p: p.stat().st_mtime for p in (cfg.output_dir / "raw").rglob("*.csv")}
    run_experiment(cfg, verbose=False)
    after = {p: p.stat().st_mtime for p in (cfg.output_dir / "raw").rglob("*.csv")}
    assert before == after


def test_finished_tasks_are_not_dispatched(tmp_path, monkeypatch):
    from tsrep import runner
    from tsrep.config import ExperimentConfig

    cfg = ExperimentConfig(name="t", datasets=["UnitTest"], resamples=[0, 1],
                           algorithms={"quant": ["extratrees"]}, candidates=[],
                           arm_groups=["raw"], results_dir=tmp_path)
    done = runner.list_tasks(cfg)[0].output_path(cfg.output_dir)
    done.parent.mkdir(parents=True)
    done.write_text("finished")
    ran = []
    monkeypatch.setattr(runner, "run_task", lambda c, t, o=False: ran.append(t))
    paths = runner.run_experiment(cfg, n_jobs=1, verbose=False)
    assert len(paths) == 2 and [t.resample for t in ran] == [1]
