import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Hazardous Waste Minimization Agent", layout="wide")

st.title("♻️ Hazardous Waste Minimization & Compliance Agent")
st.markdown("Track waste streams, identify cost drivers, and explore reduction strategies.")

# -------------------------
# SAMPLE DATA (can replace with real plant data)
# -------------------------
data = {
    "Waste Stream": ["Spent Solvent", "Acidic Rinse Water", "Metal Sludge", "Paint Sludge", "Alkaline Wastewater"],
    "EPA Code": ["F003", "D002", "D007", "F005", "D002"],
    "Volume (tons/week)": [2.5, 8.0, 1.2, 3.5, 6.0],
    "Disposal Cost ($/ton)": [1200, 300, 2500, 1800, 400],
    "pH": [7, 2, 6, 7, 12],
    "Hazard Level": ["High", "Medium", "High", "High", "Medium"]
}

df = pd.DataFrame(data)
df["Weekly Cost ($)"] = df["Volume (tons/week)"] * df["Disposal Cost ($/ton)"]

# -------------------------
# DASHBOARD
# -------------------------
st.subheader("📊 Waste Stream Overview")
st.dataframe(df, use_container_width=True)

# Top cost drivers
top = df.sort_values("Weekly Cost ($)", ascending=False).head(5)

st.subheader("💰 Top Cost & Volume Drivers")
st.bar_chart(top.set_index("Waste Stream")["Weekly Cost ($)"])

# -------------------------
# SOURCE REDUCTION MODEL
# -------------------------
st.subheader("⚙️ Source Reduction Scenario Modeling")

stream = st.selectbox("Select Waste Stream", df["Waste Stream"])

row = df[df["Waste Stream"] == stream].iloc[0]

st.write("### Selected Stream Analysis")
st.json(row.to_dict())

reduction = st.slider("Assumed Reduction via Optimization (%)", 0, 80, 25)

new_volume = row["Volume (tons/week)"] * (1 - reduction / 100)
new_cost = new_volume * row["Disposal Cost ($/ton)"]

st.write("### After Optimization Scenario")
st.metric("New Volume (tons/week)", round(new_volume, 2))
st.metric("New Weekly Cost ($)", round(new_cost, 2))
st.metric("Weekly Savings ($)", round(row["Weekly Cost ($)"] - new_cost, 2))

# -------------------------
# COMPLIANCE TRACKER
# -------------------------
st.subheader("🧾 Compliance Monitoring (90-Day Rule Simulation)")

days_in_storage = st.slider("Accumulation Days", 0, 120, 45)

if days_in_storage > 90:
    st.error("⚠️ VIOLATION: Exceeds 90-day accumulation limit (LQG Rule)")
elif days_in_storage > 75:
    st.warning("⚠️ Approaching 90-day limit")
else:
    st.success("✔ Within compliance window")

# -------------------------
# FOOTER INSIGHT
# -------------------------
st.subheader("📌 Key Insight")
st.info("Solvent and sludge streams typically offer highest ROI for recovery systems and process optimization.")