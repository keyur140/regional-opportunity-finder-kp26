# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Computes the history test of a run a second time, from the study tables up, and compares it with the run's own files.

    python tools/recheck_from_data.py --run sealed/20261219T060431Z_real_7d8cc83b            # about 1 minute
    python tools/recheck_from_data.py --run sealed/20261219T060431Z_real_7d8cc83b --learn    # also trains method B again: 2 minutes

Written from the text of the registered plan (sections 3.2, 3.3 and 4.1). It uses no code of the study (rof/).
For every group of data:

1. every 'today' year: which activities are candidates, which became strong, and method A's three scores per place;
2. the main year: every candidate, its outcome and its relatedness, one by one;
3. the main year: the three scores per place of every method, from the saved score of each candidate;
4. the AI (method C): the numbers it was shown, its answer, and that only method B's first 25 candidates changed places;
5. method B: it learned only from years whose answer was known at the 'today' year; with --learn, B is trained again
   (its trees can change a little when a number differs in the 17th digit, so small differences are accepted and shown).

tools/recheck_results.py then checks the last step, from the scores per place to the 25 registered comparisons.
Exit code 0 when everything agrees, 1 when something does not.
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

STRONG, CANDIDATE, HORIZON, FIRST_YEAR, MAIN_YEARLY, MAIN_CENSUS, TOP = 1.0, 0.5, 5, 2002, 2015, 2005, 25   # the registered plan
KEY = ["place_id", "activity_id"]
SHOWN = ["density", "rca_now", "rca_trend", "pci", "activity_growth", "ubiquity"]                           # to the AI
ORDER_B = ["density", "rca_now", "rca_trend", "pci", "eci", "log_place_size", "log_activity_size", "activity_growth", "diversity", "ubiquity"]   # to method B


# ---------- the study tables ----------

def open_file(run: Path, name: str) -> Path:
    """A file of the run, or its compressed copy in big_files/ next to the run folder (branch sealed-run-result)."""
    for p in (run / name, run.parent / "big_files" / (Path(name).name + ".gz")):
        if p.exists():
            return p
    raise SystemExit(f"Not found: {name} (looked in {run} and in {run.parent / 'big_files'})")


class Group:
    """The study table of one group: for each year one table of values (places x activities); a missing row means zero."""

    def __init__(self, df: pd.DataFrame, main_yearly: int = MAIN_YEARLY):
        self.places, self.acts = np.array(sorted(df["place_id"].unique())), np.array(sorted(df["activity_id"].unique()))
        self.x = {int(year): d.groupby(KEY)["value"].sum().unstack().reindex(index=self.places, columns=self.acts).fillna(0.0).to_numpy(float)
                  for year, d in df.groupby("year")}
        self.years = sorted(self.x)
        self.census = bool(max(np.diff(self.years)) > 1)          # years with gaps: each census is followed by the next one
        self.main = MAIN_CENSUS if self.census else main_yearly

    def today_years(self) -> list[int]:
        return self.years[:-1] if self.census else [y for y in self.years[:-1] if y >= max(FIRST_YEAR, self.years[0] + 2)]

    def outcome_years(self, today: int) -> list[int]:
        if self.census:
            return self.years[self.years.index(today) + 1:][:1]
        end = min(today + HORIZON, self.years[-1])
        return [y for y in (end - 1, end) if y > today]

    def learning_years(self) -> list[int]:
        """The years method B may learn from at the main year: the whole window of their answer is known by then."""
        first = self.years if self.census else self.years[2:]
        return [t for t in first if t < self.main and self.outcome_years(t)[-1] <= self.main and (self.census or t + HORIZON <= self.main)]


def balassa(x: np.ndarray) -> np.ndarray:
    """RCA = (the activity's share in the place) / (the activity's share in all places together)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        r = (x / x.sum(axis=1)[:, None]) / (x.sum(axis=0) / x.sum())[None, :]
    return np.where(np.isfinite(r), r, 0.0)


def relatedness(m: np.ndarray) -> np.ndarray:
    """For each activity: the share of its links (proximities) that lead to activities the place is strong in."""
    both, places_strong = m.T @ m, m.sum(axis=0)
    link = both / np.maximum(np.maximum.outer(places_strong, places_strong), 1.0)
    link[np.arange(len(link)), np.arange(len(link))] = 0.0
    total = link.sum(axis=1)
    return (m @ link) / np.where(total > 0, total, 1.0)


def complexity(m: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """ECI of the places and PCI of the activities, from the second singular vectors of the scaled table (the same
    numbers as the plan's eigenvector method). NaN for a place or an activity without any strength."""
    eci, pci = np.full(m.shape[0], np.nan), np.full(m.shape[1], np.nan)
    p, a = m.sum(axis=1) > 0, m.sum(axis=0) > 0
    s = m[np.ix_(p, a)]
    kp, ka = s.sum(axis=1), s.sum(axis=0)
    u, _, v = np.linalg.svd(s / np.sqrt(np.outer(kp, ka)), full_matrices=False)
    e, q = u[:, 1] / np.sqrt(kp), v[1] / np.sqrt(ka)
    e, q = (e - e.mean()) / e.std(), (q - q.mean()) / q.std()
    e = e * np.sign(np.corrcoef(e, kp)[0, 1])                                     # places with many strengths are the complex ones
    eci[p], pci[a] = e, q * np.sign(np.corrcoef(q, (s * e[:, None]).sum(axis=0) / ka)[0, 1])
    return eci, pci


def candidates(g: Group, today: int, full: bool = False) -> pd.DataFrame:
    """Every candidate of one 'today' year with its outcome and relatedness (plan 3.2); full: all ten numbers of method B."""
    x = g.x[today]
    before = g.years[max(g.years.index(today) - 1, 0)] if g.census else today - 2
    now = balassa(x) if g.census else np.mean([balassa(g.x[y]) for y in (today - 2, today - 1, today)], axis=0)
    later = np.mean([balassa(g.x[y]) for y in g.outcome_years(today)], axis=0)
    strong, size = (now >= STRONG).astype(float), x.sum(axis=0)
    i, j = np.nonzero((now < CANDIDATE) & (x.sum(axis=1) > 0)[:, None] & (size > 0)[None, :])
    t = pd.DataFrame({"place_id": g.places[i], "activity_id": g.acts[j], "label": (later[i, j] >= STRONG).astype(float), "density": relatedness(strong)[i, j]})
    if full:
        eci, pci = complexity(strong)
        old = g.x[before].sum(axis=0)
        with np.errstate(divide="ignore", invalid="ignore"):
            growth = np.where((size > 0) & (old > 0), np.log(size / old) / max(today - before, 1), 0.0)
        t = t.assign(rca_now=balassa(x)[i, j], rca_trend=(balassa(x) - balassa(g.x[before]))[i, j], pci=pci[j], eci=eci[i],
                     log_place_size=np.log1p(x.sum(axis=1))[i], log_activity_size=np.log1p(size)[j], activity_growth=growth[j],
                     diversity=strong.sum(axis=1)[i], ubiquity=strong.sum(axis=0)[j])
    return t


# ---------- the scores per place ----------

def place_scores(y: np.ndarray, s: np.ndarray) -> tuple[float, float, float]:
    """AUC (share of true/false pairs in the right order; a tie counts half), average precision, top-10 hit rate."""
    if np.isnan(s).any():                                                         # a method that could not be trained
        return np.nan, np.nan, np.nan
    hits = float(y[np.argsort(-s, kind="stable")[:10]].mean())
    pos, neg = int(y.sum()), int(len(y) - y.sum())
    if not pos or not neg:
        return np.nan, np.nan, hits
    _, step, count = np.unique(-s, return_inverse=True, return_counts=True)       # equal scores share one step
    true_at = np.bincount(step, weights=y, minlength=len(count))
    false_at = count - true_at
    auc = float((true_at * (neg - np.cumsum(false_at) + false_at / 2)).sum() / (pos * neg))
    return auc, float((true_at / pos * np.cumsum(true_at) / np.cumsum(count)).sum()), hits


def place_limits(y: np.ndarray, s: np.ndarray) -> tuple[float, ...]:
    """Lowest and highest scores when activities with the same relatedness (to 12 decimals) may stand in any order. The
    order of exactly equal activities depends on the 17th digit, which is not the same in two calculations."""
    order = np.argsort(-s, kind="stable")
    y, step = y[order], np.cumsum(np.r_[0, np.diff(-s[order]) > 1e-12])
    return (*place_scores(y[np.lexsort((y, step))], -np.arange(len(y), dtype=float)), *place_scores(y, -(2.0 * step + 1 - y)))


def per_place(t: pd.DataFrame, score: str, how) -> pd.DataFrame:
    y, s = t["label"].to_numpy(float), t[score].to_numpy(float)
    rows = {p: (len(i), int(y[i].sum()), *how(y[i], s[i])) for p, i in t.groupby("place_id").indices.items()}
    return pd.DataFrame.from_dict(rows, orient="index").sort_index()


def agree(mine: pd.DataFrame, run: pd.DataFrame) -> tuple[bool, int]:
    """The run's counts are equal and its three scores lie within my limits (or equal my scores). Second: places with open limits."""
    run = run.set_index("place_id").sort_index()
    if not mine.index.equals(run.index) or (mine[[0, 1]].to_numpy() != run[["n", "positives"]].to_numpy()).any():
        return False, 0
    low, high, b = mine[[2, 3, 4]].to_numpy(float), mine[list(mine.columns[-3:])].to_numpy(float), run[["auc", "ap", "p_at_10"]].to_numpy(float)
    fits = (np.isnan(low) & np.isnan(b)) | ((b >= low - 1e-9) & (b <= high + 1e-9))
    return bool(fits.all()), int((high - low > 1e-9).any(axis=1).sum())


# ---------- the AI ----------

def ai_questions(run: Path) -> dict[str, list[tuple[str, dict, list]]]:
    """For each AI model, in the order they were asked: the place's two numbers, the candidates shown, the ranking answered."""
    path, out = open_file(run, "logs/llm_calls.jsonl"), {}
    with (gzip.open if path.suffix == ".gz" else open)(path, "rt", encoding="utf-8") as f:
        for text in f:
            q = json.loads(text)
            m = re.match(r"Place \(anonymised\): (.*?)\.\nCandidates:\n(\[.*\])\nRank all", q["user"], re.S)
            if m:
                try:
                    answer = json.loads(q["response"])["ranking"]
                except (ValueError, KeyError, TypeError):
                    answer = []
                out.setdefault(q["model"], []).append((m[1], {c["code"]: c for c in json.loads(m[2])}, answer))
    return out


def check_ai(run: Path, group: str, method: str, pred: pd.DataFrame, base: np.ndarray, full: pd.DataFrame, questions: dict) -> tuple[int, int, dict]:
    """Every place's question and answer of one AI model. Returns places, candidates shown, and what is wrong (counts)."""
    values = full.set_index(KEY).reindex(pd.MultiIndex.from_frame(pred[KEY]))
    v = {k: values[k].to_numpy(float) for k in [*SHOWN, "eci", "diversity"]} | {"ml_prob": base}
    score, wrong, shown = pred[f"score_{method}"].to_numpy(float), {"numbers": 0, "order": 0, "beyond the first 25": 0}, 0
    audit = [json.loads(q) for q in (run / "backtest" / f"llm_rerank_audit_{group}_{method}.jsonl").read_text(encoding="utf-8").splitlines()]
    places = pred.groupby("place_id").indices
    if len(audit) != len(places):
        return len(places), 0, {"places without a question": len(places) - len(audit)}
    asked = {}
    for place, seen, answer in questions[audit[0]["model"]]:
        asked.setdefault(frozenset((c, n["density"], n["rca_now"], n["ml_prob"]) for c, n in seen.items()), (place, seen, answer))
    for i, q in zip(places.values(), audit):
        rows = {code: i[n] for code, n in q["codes"].items()}
        near = frozenset((c, round(v["density"][r], 3), round(v["rca_now"][r], 3), round(v["ml_prob"][r], 3)) for c, r in rows.items())
        place, seen, answer = asked.get(near) or next(
            (a for a in asked.values() if a[1].keys() == rows.keys() and all(abs(v["density"][r] - a[1][c]["density"]) < 0.000501 for c, r in rows.items())), ("", {}, []))
        same = seen and all(abs(v[k][r] - seen[c][k]) < 0.000501 for c, r in rows.items() for k in [*SHOWN, "ml_prob"])
        r = next(iter(rows.values()))
        two = re.fullmatch(r"diversity=(\d+), eci=(.+)", place)
        wrong["numbers"] += not (same and two and int(two[1]) == v["diversity"][r] and abs(float(two[2]) - v["eci"][r]) < 0.000501)
        ranked = list(dict.fromkeys(c for c in answer if c in rows))
        ranked += sorted((c for c in sorted(rows) if c not in ranked), key=lambda c: -base[rows[c]])     # codes the AI left out keep B's order
        by_score = i[np.argsort(-score[i], kind="stable")]
        wrong["order"] += [rows[c] for c in ranked] != list(by_score[:TOP])
        before = i[np.argsort(-base[i], kind="stable")]
        wrong["beyond the first 25"] += set(before[:TOP]) != set(rows.values()) or not np.array_equal(score[before[TOP:]], base[before[TOP:]])
        shown += len(rows)
    return len(places), shown, {k: n for k, n in wrong.items() if n}


# ---------- method B ----------

def learn_again(g: Group, full: pd.DataFrame, cfg: dict, used: dict) -> tuple[np.ndarray, float]:
    """Method B at the main year, trained again on the numbers computed here, with the settings that the run used (plan 3.3).
    Second: how much better the best settings are than those, on the held-out past year (0 when the choice is the same)."""
    from sklearn.ensemble import HistGradientBoostingClassifier
    train = pd.concat([candidates(g, t, full=True).assign(year=t) for t in g.learning_years()], ignore_index=True)
    most = int(cfg["backtest"]["ml_max_train_rows"])
    if len(train) > most:
        train = train.sample(most, random_state=int(cfg["seed"]))

    def fit(rows: pd.DataFrame, settings: dict):
        return HistGradientBoostingClassifier(random_state=int(cfg["seed"]), **settings).fit(rows[ORDER_B].to_numpy(), rows["label"].astype(int))

    behind = 0.0 if used == cfg["ml_params"] else np.inf          # with one past year there is no choice: the settings of the plan
    if train["year"].nunique() > 1:                               # choose the settings on past years only: the newest one is held out
        old, held = train[train["year"] < train["year"].max()], train[train["year"] == train["year"].max()]
        tried = [{**cfg["ml_params"], **s} for s in cfg["ml_tuning"]["grid"]]
        scores = [place_scores(held["label"].to_numpy(float), fit(old, s).predict_proba(held[ORDER_B].to_numpy())[:, 1])[0] for s in tried]
        behind = max(scores) - scores[tried.index(used)] if used in tried else np.inf
    return fit(train, used).predict_proba(full[ORDER_B].to_numpy())[:, 1], behind


# ---------- all checks ----------

class Report:
    def __init__(self):
        self.bad = 0

    def line(self, ok, text: str):
        self.bad += not ok
        print(("ok     " if ok else "WRONG  ") + text, flush=True)


def check_group(run: Path, group: str, scores: pd.DataFrame, stages: list[dict], questions: dict, cfg: dict, args, rep: Report) -> None:
    g = Group(pd.read_csv(open_file(run, f"data/prepared_{group}.csv"), usecols=["year", *KEY, "value"], dtype={k: str for k in KEY}, float_precision="round_trip"),
              args.main_year)
    mine = scores[scores["group"] == group]
    a = mine[mine["method"] == "A_density"]
    wrong, seen, loose = [] if sorted(a["cutoff"].unique()) == g.today_years() else ["list of years"], 0, 0
    for today in g.today_years():
        saved = a[a["cutoff"] == today]
        ok, n = agree(per_place(candidates(g, today), "density", place_limits), saved)
        ok &= set(saved["horizon"]) == {g.outcome_years(today)[-1] - today} and set(saved["is_primary"].astype(str)) == {str(today == g.main)}
        seen, loose, wrong = seen + len(saved), loose + n, wrong + ([] if ok else [today])
    rep.line(not wrong, f"{group}: candidates, outcomes and method A's scores, {g.today_years()[0]} to {g.today_years()[-1]} ({len(g.today_years())} "
             f"'today' years, {seen:,} scores per place; {loose:,} of them with equal activities)" + (f"; wrong: {wrong}" if wrong else ""))

    full = candidates(g, g.main, full=True)
    pred = pd.read_csv(run / "backtest" / f"predictions_primary_{group}.csv", dtype={k: str for k in KEY}, low_memory=False)
    both = full.merge(pred, on=KEY, how="outer", suffixes=("", "_run"), indicator=True)
    rep.line(len(both) == len(pred) and (both["_merge"] == "both").all() and (both["label"] == both["label_run"]).all()
             and (both["density"] - both["density_run"]).abs().max() < 1e-9 and (pred["density"] == pred["score_A_density"]).all(),
             f"{group}: main year {g.main}, all {len(pred):,} candidates one by one ({int(pred['label'].sum()):,} became strong)")
    methods = [c[6:] for c in pred.columns if c.startswith("score_")]
    main = mine[mine["cutoff"] == g.main]
    bad = [m for m in methods if not agree(per_place(pred, f"score_{m}", place_scores), main[main["method"] == m])[0]]
    rep.line(not bad, f"{group}: the scores per place of all {len(methods)} methods" + (f"; wrong: {bad}" if bad else ""))

    base = pred["score_B_ml" if pred["score_B_ml"].notna().all() else "score_A_density"].to_numpy(float)
    for m in (m for m in methods if m.startswith("C_")):
        places, shown, bad = check_ai(run, group, m, pred, base, full, questions)
        rep.line(not bad, f"{group}: {m[2:]}: the numbers it was shown, its answer, and only the first {TOP} moved ({places:,} places, {shown:,} candidates)"
                 + (f"; wrong: {bad}" if bad else ""))

    late = sorted({s["cutoff"] for s in stages if s["group"] == group for t in s["ml_train_cutoffs"]
                   if (g.outcome_years(t)[-1] if g.census else t + s["horizon"]) > s["cutoff"]})
    rep.line(not late, f"{group}: method B learned only from years whose answer was known" + (f"; not in {late}" if late else ""))
    if args.learn:
        used = next(q["ml_tuning"].get("best_params", cfg["ml_params"]) for q in stages if q["group"] == group and q["cutoff"] == g.main)
        s, behind = learn_again(g, full, cfg, used)
        now, saved = per_place(full.assign(again=s), "again", place_scores)[2].mean(), main[main["method"] == "B_ml"]["auc"].mean()
        rep.line(behind < 0.005 and abs(now - saved) < 0.005, f"{group}: method B trained again: mean AUC {now:.4f}, the run says {saved:.4f}; largest "
                 f"difference in one chance {np.abs(s - pred['score_B_ml'].to_numpy()).max():.1e}" + (f"; other settings score {behind:.4f} higher here" if behind else ""))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--run", required=True, help="run folder")
    ap.add_argument("--learn", action="store_true", help="also train method B again (some minutes more)")
    ap.add_argument("--main-year", type=int, default=MAIN_YEARLY, help="main 'today' year of yearly data (default: the registered 2015)")
    args = ap.parse_args(argv)
    run, rep = Path(args.run), Report()
    scores = pd.read_csv(run / "backtest" / "results_per_place.csv", low_memory=False, dtype={"place_id": str})
    stages = [s for s in json.loads((run / "manifest.json").read_text(encoding="utf-8"))["stages"] if s["stage"] == "backtest_cutoff"]
    cfg = yaml.safe_load((run / "config_used.yaml").read_text(encoding="utf-8"))
    questions = ai_questions(run) if scores["method"].str.startswith("C_").any() else {}          # a run without AI has no questions
    for group in sorted(scores["group"].unique()):
        check_group(run, group, scores, stages, questions, cfg, args, rep)
    print("Everything agrees with the run's files." if not rep.bad else f"{rep.bad} checks do not agree.")
    return 1 if rep.bad else 0


if __name__ == "__main__":
    sys.exit(main())
