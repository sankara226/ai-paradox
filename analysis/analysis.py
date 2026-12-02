"""Fetch survey answers, compute results, draw charts, refresh README numbers and rebuild the PDF.

Usage:
    python analysis/analysis.py            # uses $SHEET_CSV_URL, else data/responses.csv
    python analysis/analysis.py --demo     # fake data in a temp folder, to test the pipeline
"""
import json
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
MIN_N = 30  # below this, no results are shown in the essay
PIECES = ["b1", "b2", "b3", "b4"]
GUESSES = {"c1": "human", "c2": "ai", "c3": "human", "c4": "ai"}  # guess index 0 = person, 1 = AI
USE = ["Never", "Monthly", "Weekly", "Daily"]
FEEL = ["Excited", "Worried", "Both equally", "Neither"]

INK, MUTED, HUMAN, AI = "#1d1b18", "#6b655c", "#3f6e8c", "#c2410c"
plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "figure.dpi": 150, "savefig.bbox": "tight",
})


def load(demo: bool, out: Path) -> pd.DataFrame:
    if demo:
        return fake_data(240)
    url = os.environ.get("SHEET_CSV_URL")
    if url:
        df = pd.read_csv(url)
        df.to_csv(out / "data" / "responses.csv", index=False)
        return df
    path = out / "data" / "responses.csv"
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def fake_data(n: int) -> pd.DataFrame:
    """Plausible fake responses with a built-in label penalty, only for testing the pipeline."""
    rng = np.random.default_rng(7)
    rows = []
    for _ in range(n):
        r = {"received_at": "2026-12-02", "version": 1, "lang": rng.choice(["fr", "en"], p=[.8, .2]),
             "seconds": int(rng.integers(90, 600))}
        for k in ["a1_use", "a3_feeling"]:
            r[k] = int(rng.integers(0, 4))
        for k in ["a2_recommend", "a8_suspected"]:
            r[k] = int(rng.integers(0, 2))
        for k in ["a4_like_less", "a5_tired", "a6_ok_me", "a7_ok_others", "a9_confident"]:
            r[k] = int(rng.integers(0, 5))
        labels = rng.permutation(["human", "human", "ai", "ai"])
        for p, lab in zip(PIECES, labels):
            pen = 0.6 if lab == "ai" else 0
            r[p + "_label"] = lab
            r[p + "_quality"] = int(np.clip(round(rng.normal(3.4 - pen, 1.3)), 0, 6))
            r[p + "_effort"] = int(np.clip(round(rng.normal(3.2 - 2 * pen, 1.3)), 0, 6))
            r[p + "_share"] = int(rng.random() < (0.55 + pen / 2))  # 0 = yes
        for c in GUESSES:
            r[c + "_guess"] = int(rng.integers(0, 2))
            r[c + "_conf"] = int(rng.integers(0, 5))
        for k, m in [("d1_age", 5), ("d2_status", 5), ("d3_country", 5)]:
            r[k] = int(rng.integers(0, m))
        rows.append(r)
    return pd.DataFrame(rows)


def to_long(df: pd.DataFrame) -> pd.DataFrame:
    """One row per respondent and piece. Scales are stored 0-based, shown 1-based."""
    parts = []
    for p in PIECES:
        parts.append(pd.DataFrame({
            "rid": df.index, "piece": p, "label": df[p + "_label"],
            "quality": df[p + "_quality"] + 1, "effort": df[p + "_effort"] + 1,
            "share": (df[p + "_share"] == 0).astype(int),
        }))
    return pd.concat(parts, ignore_index=True)


def paired(long: pd.DataFrame, col: str) -> dict:
    """Each person rated 2 pieces under each label, so compare their own averages."""
    m = long.pivot_table(index="rid", columns="label", values=col, aggfunc="mean").dropna()
    diff = m["human"] - m["ai"]
    t, p = stats.ttest_1samp(diff, 0) if len(diff) > 1 else (np.nan, np.nan)
    return {"human": round(m["human"].mean(), 2), "ai": round(m["ai"].mean(), 2),
            "gap": round(diff.mean(), 2), "gap_pct": round(100 * diff.mean() / m["human"].mean(), 1),
            "p": float(p), "n": int(len(diff))}


def analyse(df: pd.DataFrame) -> dict:
    long = to_long(df)
    res = {"updated": date.today().isoformat(), "n": int(len(df)),
           "n_fr": int((df["lang"] == "fr").sum()), "n_en": int((df["lang"] == "en").sum())}
    res["use_weekly_pct"] = round(100 * (df["a1_use"] >= 2).mean())
    res["recommended_pct"] = round(100 * (df["a2_recommend"] == 0).mean())
    res["worried_pct"] = round(100 * (df["a3_feeling"] == 1).mean())
    res["excited_pct"] = round(100 * (df["a3_feeling"] == 0).mean())
    res["tired_pct"] = round(100 * (df["a5_tired"] >= 3).mean())
    res["like_less_pct"] = round(100 * (df["a4_like_less"] >= 3).mean())
    res["suspected_pct"] = round(100 * (df["a8_suspected"] == 0).mean())
    res["confident_pct"] = round(100 * (df["a9_confident"] >= 3).mean())
    res["users_who_like_less_pct"] = round(100 * (df.loc[df["a1_use"] >= 2, "a4_like_less"] >= 3).mean())

    for col in ["quality", "effort"]:
        res[col] = paired(long, col)
    share = long.groupby("label")["share"].mean()
    res["share"] = {"human": round(100 * share.get("human", 0)), "ai": round(100 * share.get("ai", 0))}

    correct = pd.DataFrame({c: (df[c + "_guess"] == (1 if truth == "ai" else 0)) for c, truth in GUESSES.items()})
    res["spot_accuracy_pct"] = round(100 * correct.values.mean())
    conf = df["a9_confident"] >= 3
    res["spot_accuracy_confident_pct"] = round(100 * correct[conf].values.mean()) if conf.any() else None
    res["spot_accuracy_unsure_pct"] = round(100 * correct[~conf].values.mean()) if (~conf).any() else None

    t, p = stats.ttest_rel(df["a6_ok_me"], df["a7_ok_others"])
    res["ok_me_pct"] = round(100 * (df["a6_ok_me"] >= 3).mean())
    res["ok_others_pct"] = round(100 * (df["a7_ok_others"] >= 3).mean())
    res["self_other_p"] = float(p)
    res["by_lang"] = {l: paired(long[long["rid"].isin(df.index[df["lang"] == l])], "quality")
                      for l in ["fr", "en"] if (df["lang"] == l).sum() >= 10}
    return res


def charts(df: pd.DataFrame, res: dict, figdir: Path) -> None:
    figdir.mkdir(parents=True, exist_ok=True)
    n = res["n"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.2), gridspec_kw={"wspace": 0.55})
    for ax, col, names, title in [(axes[0], "a1_use", USE, "How often people use AI"),
                                  (axes[1], "a3_feeling", FEEL, "How AI makes people feel")]:
        pct = df[col].value_counts(normalize=True).reindex(range(len(names)), fill_value=0) * 100
        ax.barh(names, pct, color=[MUTED] * len(names))
        ax.invert_yaxis(); ax.set_title(title, loc="left", fontsize=12); ax.set_xlabel("% of respondents")
        ax.set_xlim(0, max(pct.max() * 1.25, 10))
        for i, v in enumerate(pct):
            ax.text(v + 1, i, f"{v:.0f}%", va="center", fontsize=10, color=INK)
    fig.text(0, -0.04, f"n = {n}", color=MUTED, fontsize=9)
    fig.savefig(figdir / "1-use-and-feeling.png"); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 3.4))
    metrics = [("Quality (1-7)", res["quality"]), ("Effort (1-7)", res["effort"])]
    x = np.arange(len(metrics)); w = 0.36
    for off, key, color, name in [(-w / 2, "human", HUMAN, 'Labeled "made by a person"'),
                                  (w / 2, "ai", AI, 'Labeled "made with AI"')]:
        vals = [m[key] for _, m in metrics]
        bars = ax.bar(x + off, vals, w, color=color, label=name)
        ax.bar_label(bars, fmt="%.2f", fontsize=10, padding=3)
    ax.set_xticks(x, [m for m, _ in metrics]); ax.set_ylim(1, 7)
    ax.set_title("Same content, different label", loc="left", fontsize=12)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    fig.text(0, -0.04, f"n = {n}, each person rated 4 identical pieces with random labels", color=MUTED, fontsize=9)
    fig.savefig(figdir / "2-label-penalty.png"); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 3))
    rows = [("Everyone", res["spot_accuracy_pct"]),
            ("Feel confident they can tell", res["spot_accuracy_confident_pct"]),
            ("Not confident", res["spot_accuracy_unsure_pct"])]
    rows = [(a, b) for a, b in rows if b is not None]
    ax.barh([a for a, _ in rows], [b for _, b in rows], color=[INK, AI, MUTED][:len(rows)])
    ax.axvline(50, color=MUTED, ls="--", lw=1); ax.text(50.5, len(rows) - 0.6, "coin flip", color=MUTED, fontsize=9)
    ax.invert_yaxis(); ax.set_xlim(0, 100); ax.set_xlabel("% of correct guesses")
    ax.set_title("Can people spot AI text?", loc="left", fontsize=12)
    for i, (_, v) in enumerate(rows):
        ax.text(v + 1, i, f"{v}%", va="center", fontsize=10)
    fig.savefig(figdir / "3-spot-the-ai.png"); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 2.6))
    vals = [res["ok_me_pct"], res["ok_others_pct"]]
    ax.barh(["OK for me to use AI", "OK for others to use AI\nwithout saying so"], vals, color=[HUMAN, AI])
    ax.invert_yaxis(); ax.set_xlim(0, 100); ax.set_xlabel("% who agree")
    ax.set_title("Mine vs theirs", loc="left", fontsize=12)
    for i, v in enumerate(vals):
        ax.text(v + 1, i, f"{v}%", va="center", fontsize=10)
    fig.savefig(figdir / "4-mine-vs-theirs.png"); plt.close(fig)


def placeholders(n: int, figdir: Path) -> None:
    """Shown on GitHub and in the PDF until there are enough answers."""
    figdir.mkdir(parents=True, exist_ok=True)
    for name in ["1-use-and-feeling", "2-label-penalty", "3-spot-the-ai", "4-mine-vs-theirs"]:
        fig, ax = plt.subplots(figsize=(7, 1.6))
        ax.axis("off")
        ax.text(0.5, 0.5, f"Collecting answers: {n} so far. This chart appears at {MIN_N}.",
                ha="center", va="center", color=MUTED, fontsize=11)
        fig.savefig(figdir / f"{name}.png"); plt.close(fig)


def pval(p: float) -> str:
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"


def stat_values(res: dict | None, n: int) -> dict:
    if res is None:
        return {"status": f"Collecting answers: {n} so far, results appear from {MIN_N}."}
    q = res["quality"]
    return {
        "status": f"Live results: n = {res['n']} ({res['n_fr']} in French, {res['n_en']} in English), updated {res['updated']}.",
        "n": str(res["n"]), "use_weekly": f"{res['use_weekly_pct']}%", "worried": f"{res['worried_pct']}%",
        "excited": f"{res['excited_pct']}%", "recommended": f"{res['recommended_pct']}%",
        "like_less": f"{res['like_less_pct']}%", "users_like_less": f"{res['users_who_like_less_pct']}%",
        "tired": f"{res['tired_pct']}%", "suspected": f"{res['suspected_pct']}%",
        "confident": f"{res['confident_pct']}%", "spot": f"{res['spot_accuracy_pct']}%",
        "spot_confident": f"{res['spot_accuracy_confident_pct']}%",
        "quality_human": f"{q['human']}", "quality_ai": f"{q['ai']}", "quality_gap_pct": f"{q['gap_pct']}%",
        "quality_p": pval(q["p"]), "effort_human": f"{res['effort']['human']}", "effort_ai": f"{res['effort']['ai']}",
        "share_human": f"{res['share']['human']}%", "share_ai": f"{res['share']['ai']}%",
        "ok_me": f"{res['ok_me_pct']}%", "ok_others": f"{res['ok_others_pct']}%",
    }


def fill(text: str, values: dict) -> str:
    """Replace <!--stat:key-->old<!--/stat--> with the new value. Unknown keys become a dash."""
    return re.sub(r"<!--stat:(\w+)-->.*?<!--/stat-->",
                  lambda m: f"<!--stat:{m.group(1)}-->{values.get(m.group(1), '–')}<!--/stat-->", text, flags=re.S)


def build_pdf(readme: Path, out_pdf: Path) -> None:
    import markdown
    from weasyprint import HTML
    md = readme.read_text(encoding="utf-8")
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    md = re.sub(r"^\*\*\[Read as PDF\].*$", "", md, flags=re.M)
    body = markdown.markdown(md, extensions=["tables"])
    css = (ROOT / "paper" / "style.css").read_text(encoding="utf-8")
    html = f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=html, base_url=str(readme.parent)).write_pdf(out_pdf)


def main() -> None:
    demo = "--demo" in sys.argv
    out = Path(tempfile.mkdtemp()) if demo else ROOT
    if demo:
        (out / "data").mkdir(); (out / "paper").mkdir()
    df = load(demo, out)
    if not df.empty:
        df = df[df["seconds"] >= 60].reset_index(drop=True)
    n = len(df)
    res = analyse(df) if n >= MIN_N else None
    if res:
        charts(df, res, out / "figures")
    else:
        placeholders(n, out / "figures")
    (out / "data" / "results.json").write_text(json.dumps(res or {"n": n}, indent=2))

    readme = ROOT / "README.md"
    new = fill(readme.read_text(encoding="utf-8"), stat_values(res, n))
    target = out / "README.md"
    target.write_text(new, encoding="utf-8")
    if demo:
        for f in ["paper/style.css"]:
            (out / f).write_text((ROOT / f).read_text())
    build_pdf(target, out / "paper" / "ai-paradox.pdf")
    print(f"n = {n}, output in {out}")


if __name__ == "__main__":
    main()
