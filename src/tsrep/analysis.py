"""Aggregate raw results and compare arms.

Accuracies are first averaged over resamples for each dataset; comparisons between two
arms then use paired, dataset-level differences: mean and median difference, wins,
draws and losses, and a two-sided Wilcoxon signed-rank test, Holm-corrected within each
(algorithm, classifier, reference) family of comparisons.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

__all__ = ["load_results", "dataset_level", "compare_arms", "representation_grid",
           "plot_grid", "summarise"]

KEYS = ["algorithm", "family", "classifier", "arm", "arm_group", "representations"]


def load_results(root: str | Path) -> pd.DataFrame:
    files = sorted(Path(root, "raw").rglob("*.csv"))
    if not files:
        raise FileNotFoundError(f"no result files under {Path(root, 'raw')}")
    return pd.concat([pd.read_csv(f) for f in files], ignore_index=True)


def dataset_level(df: pd.DataFrame, metric: str = "accuracy") -> pd.DataFrame:
    ok = df[df["status"] == "ok"]
    g = ok.groupby(KEYS + ["dataset"], dropna=False)
    out = g.agg(value=(metric, "mean"), n_resamples=("resample", "nunique"),
                n_features=("n_features", "mean"),
                fit_transform_s=("fit_transform_s", "mean")).reset_index()
    return out


def _holm(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, dtype=float)
    adj = np.full_like(p, np.nan)
    valid = ~np.isnan(p)
    pv = p[valid]
    order = np.argsort(pv)
    m = len(pv)
    stepped = np.maximum.accumulate((m - np.arange(m)) * pv[order])
    res = np.empty(m)
    res[order] = np.minimum(stepped, 1.0)
    adj[valid] = res
    return adj


def compare_arms(dl: pd.DataFrame, reference: str = "raw",
                 tol: float = 1e-9) -> pd.DataFrame:
    """Compare every arm with ``reference`` within each (algorithm, classifier)."""
    rows = []
    for (algo, clf), sub in dl.groupby(["algorithm", "classifier"]):
        wide = sub.pivot_table(index="dataset", columns="arm", values="value")
        if reference not in wide:
            continue
        meta = sub.drop_duplicates("arm").set_index("arm")
        for arm in wide.columns:
            if arm == reference:
                continue
            pair = wide[[reference, arm]].dropna()
            d = pair[arm] - pair[reference]
            n = len(d)
            nonzero = d[np.abs(d) > tol]
            p = (wilcoxon(nonzero).pvalue if len(nonzero) >= 2 else np.nan)
            rows.append(dict(
                algorithm=algo, family=meta.loc[arm, "family"], classifier=clf,
                reference=reference, arm=arm, arm_group=meta.loc[arm, "arm_group"],
                representations=meta.loc[arm, "representations"], n_datasets=n,
                mean_reference=pair[reference].mean(), mean_arm=pair[arm].mean(),
                mean_delta=d.mean(), median_delta=d.median(),
                wins=int((d > tol).sum()), draws=int((np.abs(d) <= tol).sum()),
                losses=int((d < -tol).sum()), p_wilcoxon=p,
            ))
    res = pd.DataFrame(rows)
    if res.empty:
        return res
    res["p_holm"] = np.nan
    for _, idx in res.groupby(["algorithm", "classifier"]).groups.items():
        res.loc[idx, "p_holm"] = _holm(res.loc[idx, "p_wilcoxon"].to_numpy())
    return res.sort_values(["algorithm", "classifier", "mean_delta"],
                           ascending=[True, True, False]).reset_index(drop=True)


PLACEBO_ARM = "raw+raw#2@add"


def representation_grid(comp: pd.DataFrame, value: str = "mean_delta",
                        reference: str = "raw",
                        group: str = "raw_plus_each") -> pd.DataFrame:
    """Rows: algorithm / classifier; columns: the representation added to raw.

    Default: matched-budget "raw + X" arms against raw only. With
    ``reference=PLACEBO_ARM, group="additive"``: additive "raw + X" arms against the
    placebo, i.e. the gain beyond what a second set of raw-series features gives.
    """
    sub = comp[(comp["reference"] == reference) & (comp["arm_group"] == group)]
    sub = sub[sub["arm"] != reference]
    if sub.empty:
        return pd.DataFrame()
    added = (sub["arm"].str.replace("raw+", "", regex=False)
             .str.replace("@add", "", regex=False))
    sub = sub.assign(added=added, row=sub["algorithm"] + " / " + sub["classifier"])
    grid = sub.pivot(index="row", columns="added", values=value)
    # Columns in registry order: linear filters first, then nonlinear transforms.
    from .representations import REPRESENTATIONS

    order = [r for r in REPRESENTATIONS if r in grid.columns]
    return grid[order + [c for c in grid.columns if c not in order]]


def plot_grid(grid: pd.DataFrame, path: Path, title: str, n_datasets: int,
              subtitle: str = "Raw + one representation",
              reference_label: str = "raw only") -> None:
    """Diverging heatmap of mean accuracy change (points) against a reference arm."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

    if grid.empty:
        return
    vals = grid.to_numpy(dtype=float) * 100  # accuracy points
    lim = max(0.5, float(np.nanmax(np.abs(vals))))
    cmap = LinearSegmentedColormap.from_list(
        "redgreyblue", ["#e34948", "#f0efec", "#2a78d6"])
    cmap.set_bad("#ffffff")
    fig_w = 1.2 + 0.9 * vals.shape[1]
    fig_h = 1.4 + 0.5 * vals.shape[0]
    fig, ax = plt.subplots(figsize=(fig_w, fig_h), dpi=150)
    fig.patch.set_facecolor("#fcfcfb")
    im = ax.imshow(np.ma.masked_invalid(vals), cmap=cmap,
                   norm=TwoSlopeNorm(vcenter=0, vmin=-lim, vmax=lim), aspect="auto")
    ax.set_xticks(range(vals.shape[1]), grid.columns, rotation=40, ha="right",
                  color="#3b3b38", fontsize=9)
    ax.set_yticks(range(vals.shape[0]), grid.index, color="#3b3b38", fontsize=9)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(which="both", length=0)
    ax.set_xticks(np.arange(-0.5, vals.shape[1]), minor=True)
    ax.set_yticks(np.arange(-0.5, vals.shape[0]), minor=True)
    ax.grid(which="minor", color="#fcfcfb", linewidth=2)
    for i in range(vals.shape[0]):
        for j in range(vals.shape[1]):
            if not np.isnan(vals[i, j]):
                ax.text(j, i, f"{vals[i, j]:+.2f}", ha="center", va="center",
                        fontsize=8, color="#1f1f1d")
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label(f"Mean accuracy change vs {reference_label} (points)", color="#3b3b38",
                 fontsize=8)
    cb.outline.set_visible(False)
    ax.set_title(f"{title}\n{subtitle}, {n_datasets} datasets",
                 loc="left", fontsize=10, color="#1f1f1d")
    ax.set_xlabel("Added representation", color="#3b3b38", fontsize=9)
    fig.tight_layout()
    fig.savefig(path.with_suffix(".png"), facecolor=fig.get_facecolor())
    fig.savefig(path.with_suffix(".svg"), facecolor=fig.get_facecolor())
    plt.close(fig)


def _md_table(df: pd.DataFrame, floatfmt: str = "{:.4f}") -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |",
             "| " + " | ".join("---" for _ in cols) + " |"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, float):
                cells.append("" if np.isnan(v) else floatfmt.format(v))
            else:
                cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def summarise(root: str | Path, metric: str = "accuracy") -> Path:
    """Write ``summary/`` (CSV tables, heatmap, summary.md) for one experiment."""
    root = Path(root)
    out = root / "summary"
    out.mkdir(parents=True, exist_ok=True)
    df = load_results(root)
    df.to_csv(out / "all_results.csv", index=False)
    dl = dataset_level(df, metric)
    dl.to_csv(out / f"dataset_level_{metric}.csv", index=False)

    comps = [compare_arms(dl, reference=r) for r in ("raw", "published", PLACEBO_ARM)]
    comp = pd.concat([c for c in comps if not c.empty], ignore_index=True)
    comp.to_csv(out / f"comparisons_{metric}.csv", index=False)
    n_ds = dl["dataset"].nunique()
    grid = representation_grid(comp)
    if not grid.empty:
        grid.to_csv(out / f"grid_mean_delta_{metric}.csv")
        plot_grid(grid, out / f"grid_mean_delta_{metric}", root.name, n_ds)
    pgrid = representation_grid(comp, reference=PLACEBO_ARM, group="additive")
    if not pgrid.empty:
        pgrid.to_csv(out / f"grid_vs_placebo_{metric}.csv")
        plot_grid(pgrid, out / f"grid_vs_placebo_{metric}", root.name, n_ds,
                  subtitle="Raw + one representation at full budget each",
                  reference_label="placebo (second raw set)")

    errors = df[df["status"] != "ok"]
    n_rs = df["resample"].nunique()
    lines = [
        f"# Summary: {root.name}",
        "",
        f"{n_ds} datasets, {n_rs} resamples, {df['algorithm'].nunique()} algorithms, "
        f"{len(df)} result rows ({len(errors)} errors). Metric: {metric}, averaged over "
        "resamples per dataset; deltas are in accuracy (0-1 scale).",
        "",
    ]
    if not grid.empty:
        lines += ["## Raw + one representation vs raw only (mean delta)", "",
                  f"![grid](grid_mean_delta_{metric}.png)", "",
                  _md_table(grid.reset_index()), ""]
    if not pgrid.empty:
        lines += ["## Additive raw + one representation vs placebo (mean delta)", "",
                  "Each representation at full budget; the placebo adds a second, "
                  "differently seeded set of raw-series features. A positive delta is a "
                  "gain beyond feature count.", "",
                  f"![placebo](grid_vs_placebo_{metric}.png)", "",
                  _md_table(pgrid.reset_index()), ""]
    show = ["algorithm", "classifier", "reference", "arm", "n_datasets", "mean_arm",
            "mean_delta", "wins", "draws", "losses", "p_holm"]
    extra = comp[(comp["reference"] == "published")
                 & comp["arm_group"].isin(["default_plus_each", "default_minus_each",
                                           "custom"])] if not comp.empty else comp
    if not extra.empty:
        lines += ["## Default plus or minus one, and custom arms, vs published", "",
                  "Arms with an `@native` suffix keep each representation at its native "
                  "size, so they differ from the published default by one "
                  "representation only.", "", _md_table(extra[show]), ""]
    if not comp.empty:
        lines += ["## All comparisons", "", _md_table(comp[show]), ""]
    if len(errors):
        e = (errors.groupby(["algorithm", "arm", "error"]).size()
             .reset_index(name="count"))
        lines += ["## Errors", "", _md_table(e), ""]
    (out / "summary.md").write_text("\n".join(lines))
    return out
