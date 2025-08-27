
import streamlit as st

st.set_page_config(page_title="Kafaa OE Assessment", layout="wide")
from components.boot import boot
mode = boot()

st.title("Kafaa OE Assessment Platform")
st.caption("Start with the Guided Tour or open a saved workspace. Use Reviewer mode for approvals.")

# Quick entry points
st.caption("Start via **Guided Tour** in the sidebar.")
st.caption("Open **Home Gallery** in the sidebar.")
st.caption("Open **Workspace Manager** in the sidebar.")
st.caption("Open **Export** in the sidebar.")

st.markdown("---")
st.subheader("What to expect")

steps = [
    "01a — Data Collection (inputs & uploads)",
    "02a — Financial Assessment (targets & cash ratios)",
    "03a — Product Selection (champion product)",
    "03b — VSM Charter (scope & goals)",
    "04a — Value Chain Assessment (benchmarks & follow‑ups)",
    "05a — Observations (PQCDSM with confidence)",
    "07a — Quantification (savings, frozen cash, opportunity)",
    "08a — Export (full PPTX/PDF, brand modes, appendix)"
]
for s in steps:
    st.write(f"• {s}")