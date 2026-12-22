# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Web app: choose a place, see opportunities, maps and charts, read the report, and ask anything.

Start with:  streamlit run app/streamlit_app.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from display_names import continent as continent_name, every_name, most_common, place as place_name, product, products  # noqa: E402
from rof.authorship import AI_ASSISTANCE, AUTHOR_NOTE, AUTHOR_ORCID, AUTHOR_WITH_LAB, LAB_EMAIL, LAB_NAME, LAB_NOTE  # noqa: E402
from rof.chat import answer, build_facts, find_places  # noqa: E402
from rof.llm_client import LLMClient  # noqa: E402
from rof.reports import LABELS, color, label, slug  # noqa: E402
from rof.verify import verify_run  # noqa: E402

st.set_page_config(page_title="Regional Opportunity Finder", page_icon="🌍", layout="wide")
RUNS = ROOT / "outputs" / "runs"
LEVELS = {"country": "Continent / Country", "state": "Indian state", "district": "Indian district", "taluka": "Indian taluka"}


@st.cache_data
def load_run(run_dir: str):
    d = Path(run_dir)
    o, s = pd.read_csv(d / "forecast/opportunities.csv", low_memory=False), pd.read_csv(d / "forecast/strengths.csv", low_memory=False)
    o["place_name"] = o["place_name"].map(place_name)
    o["continent"] = [continent_name(i, c) for i, c in zip(o["place_id"], o["continent"])]
    o["in_group"] = [every_name(products(n, i)) if g == "exports_country" else "" for n, i, g in zip(o["activity_name"], o["activity_id"], o["group"])]
    for t in (o, s):                     # trade of countries: official names, shortened for charts and tables; other sources: their own names
        t["activity_name"] = [product(n, i, 70) if g == "exports_country" else product(n, i, official_names=False)
                              for n, i, g in zip(t["activity_name"], t["activity_id"], t["group"])]
    return (o, s,
            pd.read_csv(d / "backtest/results_per_place.csv"), pd.read_csv(d / "backtest/comparisons.csv"),
            json.loads((d / "manifest.json").read_text()))


runs = sorted([p.name for p in RUNS.glob("*") if (p / "manifest.json").exists()], reverse=True) if RUNS.exists() else []
if not runs:
    st.error("No finished runs yet. In a terminal run:  python -m rof run")
    st.stop()

with st.sidebar:
    st.title("🌍 Opportunity Finder")
    run_id = st.selectbox("Run", runs, index=0)
    opps, strengths, results, comps, manifest = load_run(str(RUNS / run_id))
    cfg = manifest["config"]
    synthetic = cfg["data"]["source"] == "synthetic"
    groups = sorted(opps["group"].unique())
    outcome = st.radio("What to look at", sorted({g.split("_")[0] for g in groups}, reverse=True),
                       format_func=lambda x: {"exports": "Export products", "employment": "Industries (jobs)"}[x])
    levels = [lv for lv in LEVELS if f"{outcome}_{lv}" in groups]
    level_choice = st.radio("Level", ["World"] * ("country" in levels) + [LEVELS[lv] for lv in levels])
    level = next((lv for lv in levels if LEVELS[lv] == level_choice), "country")
    group = f"{outcome}_{level}"
    g_opps = opps[opps["group"] == group]
    place = None
    continent = None
    if level_choice == "Continent / Country":
        continent = st.selectbox("Continent", ["All"] + sorted(g_opps["continent"].unique()))
        pool = g_opps if continent == "All" else g_opps[g_opps["continent"] == continent]
        names = pool.drop_duplicates("place_id").sort_values("place_name")
        pick = st.selectbox("Country", ["(whole continent)"] + names["place_name"].tolist())
        if pick != "(whole continent)":
            place = names[names["place_name"] == pick]["place_id"].iloc[0]
    elif level != "country":
        names = g_opps.drop_duplicates("place_id").sort_values("place_name")
        everything = f"(all {level}s)"
        pick = st.selectbox(level.capitalize(), [everything] + names["place_name"].tolist())
        if pick != everything:
            place = names[names["place_name"] == pick]["place_id"].iloc[0]
    st.divider()
    st.caption("AI model for the Ask tab")
    llm_cfg = dict(cfg["llm"])
    llm_cfg["provider"] = st.selectbox("Provider", ["none", "ollama", "openai_compatible"],
                                       index=["none", "ollama", "openai_compatible"].index(llm_cfg.get("provider", "none")))
    llm_cfg["model"] = st.text_input("Model", (llm_cfg.get("models") or [llm_cfg.get("model", "qwen2.5:7b-instruct")])[0])
    llm_cfg["base_url"] = st.text_input("Address", llm_cfg.get("base_url", "http://localhost:11434"))
    st.divider()
    st.caption(f"**About** · {LAB_NAME}  \n{AUTHOR_WITH_LAB}  \n{AUTHOR_ORCID}  \n{AUTHOR_NOTE}  \n{LAB_NOTE}  \n"
               f"Lab contact: {LAB_EMAIL}  \nUse of AI assistance: {AI_ASSISTANCE}  \n"
               "Licence: code AGPL-3.0-only or commercial licence (COMMERCIAL.md); outputs CC BY 4.0, Indian data non-commercial (NOTICE.md).")

if synthetic:
    st.warning("DEMO DATA: this run uses synthetic (made-up) data to test the software. It says nothing about real places.")

title = {None: level_choice}.get(place, None) or g_opps[g_opps["place_id"] == place]["place_name"].iloc[0]
st.header(f"{title} · {'Export products' if outcome == 'exports' else 'Industries (jobs)'}")

tabs = st.tabs(["Overview", "Opportunities", "Written report", "Ask anything", "Benchmark (history test)", "Trust & fingerprints"])

tested = results[results["group"] == group]                                # empty for a group that only has lists
main_year = tested.loc[tested["is_primary"].astype(bool), "cutoff"].max()   # each group has its own; an exploratory run has none
g_str = strengths[strengths["group"] == group]
prof = g_str.groupby("place_id").agg(eci=("eci", "first"), diversity=("diversity", "first"), total=("total_value", "first")).reset_index()
first = g_opps[g_opps["rank"] == 1][["place_id", "place_name", "continent", "activity_name", "ml_prob"]]
prof = prof.merge(first, on="place_id", how="left")
named = (g_opps["in_group"] != "").any()                                   # trade of countries: the official names are known

with tabs[0]:
    c1, c2, c3 = st.columns(3)
    c1.metric("Places", prof["place_id"].nunique())
    c2.metric("Data up to", int(g_opps["data_year"].max()))
    c3.metric("Main test year", int(main_year) if pd.notna(main_year) else "none" if len(tested) else "not tested")
    if group.endswith("country"):
        view = prof if not continent or continent == "All" else prof[prof["continent"] == continent]
        fig = px.choropleth(view, locations="place_id", color="eci", hover_name="place_name",
                            hover_data={"activity_name": True, "diversity": True},
                            color_continuous_scale="Blues", labels={"eci": "Economic complexity", "activity_name": "Top opportunity"})
        fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=430)
        st.plotly_chart(fig, width="stretch")
    else:
        fig = px.bar(prof.sort_values("eci").tail(40), x="eci", y="place_name", orientation="h", hover_data=["activity_name"],
                     labels={"eci": "Economic complexity", "place_name": "", "activity_name": "Top opportunity"}, height=750)
        fig.update_yaxes(dtick=1)
        st.plotly_chart(fig, width="stretch")
        if len(prof) > 40:
            st.caption(f"The 40 places with the highest economic complexity, of {len(prof):,}.")
    st.subheader("Most common top opportunities")
    common = pd.DataFrame([(n, p) for n, _, p in most_common(g_opps[g_opps["rank"] <= 3], 15)], columns=["activity", "places"])
    st.plotly_chart(px.bar(common, x="places", y="activity", orientation="h", labels={"activity": ""}), width="stretch")
    if outcome == "exports":
        st.caption("Number of places where the product is ranked 1 to 3. HS is the official customs code of a group of products."
                   + (" The table under \"Opportunities\" shows the official names of everything in a group." if named else ""))

with tabs[1]:
    sub = g_opps if place is None else g_opps[g_opps["place_id"] == place]
    if continent and continent != "All" and place is None:
        sub = sub[sub["continent"] == continent]
    sub = sub.copy()
    if "safety_level" not in sub:
        sub["safety_level"], sub["safety_warning"] = 3, ""
    sub["warning"] = sub.apply(lambda r: f"⚠ {r['safety_warning']}" if r["safety_level"] == 2 else "", axis=1)
    show = sub[["place_name", "rank", "activity_name", "warning", "ml_prob", "density", "growth_pct_per_year", "pci", "related_strengths",
                *(["in_group"] if named else []), "fact_sha256"]].copy()
    show["ml_prob"] = (show["ml_prob"] * 100).round(1)
    show = show.rename(columns={"place_name": "place", "activity_name": "opportunity", "ml_prob": "chance %", "density": "relatedness",
                                "growth_pct_per_year": "growth of the activity %/yr", "pci": "complexity", "related_strengths": "builds on",
                                "in_group": "official names of everything in the group", "fact_sha256": "fingerprint"})
    if place is not None:
        st.plotly_chart(px.bar(show.sort_values("rank", ascending=False), x="chance %", y="opportunity", orientation="h",
                               hover_data=["relatedness", "growth of the activity %/yr"], labels={"opportunity": ""}), width="stretch")
        if sub["method_used"].astype(str).str.startswith("C_").any():
            st.caption("An AI model set the order of the first places, so the chances are not in falling order.")
        st.plotly_chart(px.scatter(show, x="relatedness", y="complexity", size=show["chance %"].fillna(1).clip(lower=1), text="rank",
                                   hover_name="opportunity", title="Fit (relatedness) vs. complexity. The number is the rank").update_traces(textposition="top center"),
                        width="stretch")
    st.dataframe(show, width="stretch", hide_index=True)
    if named:
        st.caption("Under \"builds on\" only short names are known: the first words of the first product in a group.")
    st.download_button("Download this table (CSV)", show.to_csv(index=False), file_name=f"opportunities_{group}.csv")
    xlog = RUNS / run_id / "forecast/safety_exclusions_log.csv"
    if xlog.exists():
        x = pd.read_csv(xlog)
        x = x[(x["group"] == group) & x["would_be_in_top_n"]]
        if place is not None:
            x = x[x["place_id"] == place]
        with st.expander(f"Held back by the safety policy (level 1, never recommended): {len(x)} in the top lists here"):
            st.caption("Weapons and explosives are never shown as opportunities. They are listed here with the rank they "
                       "would have had, so nothing is hidden. Scores and the history test are not changed by the policy.")
            st.dataframe(x[["place_id", "activity_id", "safety_label", "rank_if_shown", "safety_rule"]], hide_index=True,
                         width="stretch")

with tabs[2]:
    rdir = RUNS / run_id / "reports"
    if place is not None:
        folder = "india_states" if group.endswith("state") else "countries"
        rp = rdir / folder / f"{slug(place)}.md"
    elif level != "country":
        rp = rdir / "india_states" / "_india_overview.md"
    elif continent and continent != "All":
        rp = rdir / "continents" / f"{slug(continent)}.md"
    else:
        rp = rdir / "world.md"
    if rp.exists():
        text = rp.read_text()
        st.download_button("Download report (HTML)", rp.with_suffix(".html").read_bytes(), file_name=rp.with_suffix(".html").name)
        for part in text.split("!["):
            if "](" in part and part.split("](")[1].split(")")[0].endswith(".png"):
                alt, rest = part.split("](", 1)
                img, after = rest.split(")", 1)
                st.image(str((rp.parent / img).resolve()))
                st.markdown(after, unsafe_allow_html=True)
            else:
                st.markdown(part, unsafe_allow_html=True)
    else:
        st.info("No written report for this selection. Reports exist for the world, continents, countries, Indian states and districts.")

with tabs[3]:
    st.caption("Ask in your own words. Answers use only the computed results, and every number is checked. "
               "Example: 'What should Gujarat build next and why?'")
    client = LLMClient(llm_cfg)
    if "chat" not in st.session_state:
        st.session_state.chat = []
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.markdown(m["content"].replace("\n", "  \n"))      # two spaces keep the line breaks
    q = st.chat_input("Ask anything about opportunities, places, or how reliable the results are")
    if q:
        st.session_state.chat.append({"role": "user", "content": q})
        with st.chat_message("user"):
            st.markdown(q)
        pids = find_places(q, opps) or ([place] if place else [])
        facts = build_facts(q, opps, strengths, results, int(cfg["backtest"]["primary_cutoff"]), pids)
        with st.chat_message("assistant"):
            with st.spinner("Thinking with checked facts..."):
                out = answer(client if client.enabled else None, q, facts, st.session_state.chat)
            st.markdown(out["text"].replace("\n", "  \n"))
            badge = {"llm_checked": "✅ All numbers checked against the data",
                     "llm_unverified": f"⚠️ Some numbers could not be verified: {out['check']['unmatched']}",
                     "facts_only": "ℹ️ No AI model connected: showing checked facts", "error": "❌ Model error"}[out["mode"]]
            st.caption(badge)
            with st.expander("Facts used"):
                st.json(facts)
        st.session_state.chat.append({"role": "assistant", "content": out["text"]})

with tabs[4]:
    r = tested
    metric = st.selectbox("Score", ["auc", "p_at_10", "ap"], format_func=lambda m: {"auc": "AUC (0.5 = guessing)", "p_at_10": "Top-10 hit rate", "ap": "Average precision"}[m])
    lb = r.groupby(["cutoff", "method"])[metric].mean().reset_index()
    cmap = {label(m): color(m) for m in lb["method"].unique()}
    lb["method"] = lb["method"].map(label)
    st.plotly_chart(px.line(lb, x="cutoff", y=metric, color="method", markers=True, color_discrete_map=cmap,
                            category_orders={"method": [LABELS[k] for k in LABELS] + sorted(m for m in lb["method"].unique() if m.startswith("C:"))},
                            labels={"cutoff": "'Today' year in the history test"}), width="stretch")
    prim = (r if pd.isna(main_year) else r[r["cutoff"] == main_year]).groupby("method")[["auc", "ap", "p_at_10"]].mean().round(3).reset_index()
    prim["method"] = prim["method"].map(label)
    st.subheader(f"Leaderboard, main year {int(main_year)}" if pd.notna(main_year) else "Leaderboard, average of all tested years" if len(r)
                 else "This group has lists only, no history test")
    st.dataframe(prim.sort_values("auc", ascending=False), hide_index=True, width="stretch")
    st.subheader("Preregistered paired tests")
    pairs = comps[comps["group"] == group].round(4)
    pairs = pairs.iloc[((pairs["analysis"] != "primary") * 2 + (pairs["metric"] != "auc")).argsort(kind="stable")]      # the registered main score first
    pairs["analysis"] = pairs["analysis"].replace({"primary": "main year", "pooled_all_cutoffs": "all tested years"})
    for c in ("p_value", "p_holm"):
        pairs[c] = ["" if pd.isna(v) else "below 0.0001" if v < 0.0001 else f"{v:.4f}" for v in pairs[c]]
    st.dataframe(pairs, hide_index=True, width="stretch")

with tabs[5]:
    st.write(f"Run **{run_id}** · config SHA-256 `{manifest['config_sha256']}` · code SHA-256 `{manifest['code_sha256']['combined']}`")
    if st.button("Re-check every file's SHA-256 now"):
        ok = verify_run(RUNS / run_id)
        st.success("All files match their fingerprints.") if ok else st.error(f"Some files changed after the run or are missing. To see which: python -m rof verify --run-dir outputs/runs/{run_id}")
    for w in manifest.get("warnings", []):
        st.warning(w)
    st.json({k: manifest[k] for k in ["inputs", "outputs", "environment"]}, expanded=False)
