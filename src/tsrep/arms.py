"""Experimental arms: which representations each run of an algorithm uses."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

from .algorithms import AlgorithmSpec
from .representations import get_representation

__all__ = ["Arm", "build_arms", "ARM_GROUPS", "BUDGETS", "PLACEBO"]

ARM_GROUPS = (
    "raw",                 # raw series only, matched budget
    "raw_plus_each",       # raw + each candidate in turn, matched budget
    "published",           # algorithm's own default, published settings
    "all",                 # raw + every candidate, matched budget
    "default_plus_each",   # default set + each candidate not in it, matched budget
    "default_minus_each",  # default set minus each non-raw member, matched budget
    "additive",            # raw + each candidate, full budget each, plus the placebo
    "placebo",             # the placebo arm of "additive" only
)

PLACEBO = "raw#2"  # second, differently seeded copy of the raw series


@dataclass(frozen=True)
class Arm:
    name: str
    group: str
    representations: tuple[str, ...] | None  # None: published configuration
    budget: str = "matched"  # "matched": total split evenly; "additive": full each

    @property
    def is_published(self) -> bool:
        return self.representations is None

    def label(self) -> str:
        return "published" if self.representations is None else "+".join(
            self.representations)


BUDGETS = ("matched", "additive", "native")


def build_arms(spec: AlgorithmSpec, candidates: Sequence[str], groups: Iterable[str],
               custom: Mapping[str, Sequence[str]] | None = None,
               extra_candidates: Sequence[str] = (),
               group_budgets: Mapping[str, str] | None = None) -> list[Arm]:
    """Build the arms of one algorithm, without duplicates (first name wins).

    ``extra_candidates`` are added to ``candidates`` for this algorithm in every group
    except ``all``, which keeps the shared list so that it means the same thing for
    every algorithm. ``group_budgets`` overrides the budget of the matched-budget
    groups (``default_plus_each``, ``default_minus_each``, ...); arms with a budget
    other than ``matched`` get an ``@<budget>`` suffix.
    """
    shared = list(candidates)
    candidates = list(dict.fromkeys([*shared, *extra_candidates]))
    for c in candidates:
        get_representation(c)  # validates the name
    groups = list(groups)
    unknown = set(groups) - set(ARM_GROUPS)
    if unknown:
        raise ValueError(f"unknown arm groups {sorted(unknown)}; known: {ARM_GROUPS}")
    group_budgets = dict(group_budgets or {})
    bad = {g: b for g, b in group_budgets.items()
           if b not in BUDGETS or g in ("published", "additive", "placebo")}
    if bad:
        raise ValueError(f"invalid group budgets {bad}; budgets: {BUDGETS}, not for "
                         "the published or additive groups")

    default = tuple(spec.default_representations)
    arms: list[Arm] = []

    def add(name: str, group: str, reps: tuple[str, ...] | None,
            budget: str | None = None) -> None:
        if budget is None:
            budget = group_budgets.get(group, "matched")
            if budget != "matched":
                name = f"{name}@{budget}"
        if reps is not None:
            reps = tuple(dict.fromkeys(reps))  # drop repeats, keep order
        if any(a.representations == reps and a.budget == budget and reps is not None
               for a in arms):
            return
        if any(a.name == name for a in arms):
            return
        arms.append(Arm(name, group, reps, budget))

    for group in groups:
        if group == "raw":
            add("raw", group, ("raw",))
        elif group == "raw_plus_each":
            for c in candidates:
                if c != "raw":
                    add(f"raw+{c}", group, ("raw", c))
        elif group == "published":
            add("published", group, None)
        elif group == "all":
            add("all", group, ("raw", *[c for c in shared if c != "raw"]))
        elif group == "default_plus_each":
            for c in candidates:
                if c not in default:
                    add(f"default+{c}", group, (*default, c))
        elif group == "default_minus_each":
            for d in default:
                if d != "raw" and len(default) > 1:
                    add(f"default-{d}", group, tuple(x for x in default if x != d))
        elif group == "additive":
            # Each representation keeps the full budget, so these arms have twice the
            # features of "raw". The placebo adds a second, differently seeded set of
            # raw-series features: a gain over it is not explained by feature count.
            for c in candidates:
                if c != "raw":
                    add(f"raw+{c}@add", group, ("raw", c), "additive")
            add(f"raw+{PLACEBO}@add", group, ("raw", PLACEBO), "additive")
        elif group == "placebo":
            add(f"raw+{PLACEBO}@add", group, ("raw", PLACEBO), "additive")
    for name, reps in (custom or {}).items():
        for r in reps:
            get_representation(r)
        add(name, "custom", tuple(reps))
    return arms
