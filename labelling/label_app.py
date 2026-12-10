"""Simple Streamlit page for labelling the gold set, one review at a time.

Run:  streamlit run labelling/label_app.py
Every click is saved to gold_set_to_label.csv straight away, so you can close the page
and continue later: it opens at the first review that has no label yet.
Stars, product and any other hints are never shown (the CSV does not contain them).
"""
import html
import os
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
CSV = Path(os.environ.get("GOLD_CSV", ROOT / "gold_set_to_label.csv"))
GUIDE = ROOT / "annotation_guideline.md"
LABELS = ["negative", "neutral", "positive"]

st.set_page_config(page_title="Gold-set labelling", layout="centered")


def load() -> pd.DataFrame:
    return pd.read_csv(CSV, dtype=str, keep_default_na=False)


def save(df: pd.DataFrame) -> None:
    tmp = CSV.with_suffix(".tmp")      # write to a temp file first so the CSV is never half-written
    df.to_csv(tmp, index=False)
    tmp.replace(CSV)


def first_unlabelled(df: pd.DataFrame) -> int:
    todo = df.index[df["human_label"] == ""]
    return int(todo[0]) if len(todo) else len(df) - 1


df = load()
n, done = len(df), int((df["human_label"] != "").sum())
if "idx" not in st.session_state:
    st.session_state.idx = first_unlabelled(df)
idx = min(max(st.session_state.idx, 0), n - 1)


def set_label(label: str) -> None:
    d = load()
    d.loc[idx, "human_label"] = label
    save(d)                                        # saved immediately
    nxt = d.index[(d["human_label"] == "") & (d.index > idx)]
    st.session_state.idx = int(nxt[0]) if len(nxt) else min(idx + 1, n - 1)


def go(step: int) -> None:
    st.session_state.idx = min(max(idx + step, 0), n - 1)


st.title("Label the review")
st.progress(done / n, text=f"{done}/{n} labelled")
if done == n:
    st.success("All reviews are labelled. You can close this page.")

row = df.loc[idx]
st.caption(f"Review {idx + 1} of {n}  |  {row['category']}")
st.markdown(
    "<div style='font-size:1.2rem;line-height:1.6;white-space:pre-wrap;padding:1rem;"
    "border:1px solid #ccc;border-radius:8px;'>" + html.escape(row["text"]) + "</div>",
    unsafe_allow_html=True,
)
if row["human_label"]:
    st.info(f"Current label: **{row['human_label']}** (click a button below to change it)")

st.write("")
cols = st.columns(3)
for col, label in zip(cols, LABELS):
    col.button(label.capitalize(), key=f"btn_{label}", use_container_width=True,
               type="primary" if label == row["human_label"] else "secondary",
               on_click=set_label, args=(label,))

nav = st.columns(3)
nav[0].button("Back", on_click=go, args=(-1,), disabled=idx == 0, use_container_width=True)
nav[1].button("Skip for now", on_click=go, args=(1,), disabled=idx == n - 1, use_container_width=True)
nav[2].button("Go to first unlabelled", on_click=lambda: st.session_state.update(idx=first_unlabelled(load())),
              use_container_width=True)

with st.expander("Annotation guideline"):
    st.markdown(GUIDE.read_text() if GUIDE.exists() else "annotation_guideline.md not found")
