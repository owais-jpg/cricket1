#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
import joblib
import numpy as np

# Load model and scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

# Page Configuration
st.set_page_config(
    page_title="Cricket Scorecard",
    page_icon="🏏",
    layout="centered"
)

# Title
st.title("🏏 Simple Cricket Scorecard")
st.write("Enter the match details below and generate the scorecard.")

# -----------------------
# Team Details
# -----------------------
team = st.text_input("Team Name", "India")

runs = st.number_input("Total Runs", min_value=0, value=150)

wickets = st.number_input("Wickets Lost", min_value=0, max_value=10, value=5)

overs = st.number_input("Overs Played", min_value=0.1, max_value=50.0, value=20.0, step=0.1)

fours = st.number_input("Number of Fours", min_value=0, value=12)

sixes = st.number_input("Number of Sixes", min_value=0, value=6)

# -----------------------
# Generate Scorecard
# -----------------------
if st.button("Generate Scorecard"):

    run_rate = runs / overs
    boundary_runs = (fours * 4) + (sixes * 6)
    singles = runs - boundary_runs

    st.success("✅ Scorecard Generated Successfully!")

    st.markdown("---")
    st.subheader("🏏 Match Scorecard")

    st.write(f"**Team Name :** {team}")
    st.write(f"**Score :** {runs}/{wickets}")
    st.write(f"**Overs :** {overs}")
    st.write(f"**Run Rate :** {run_rate:.2f}")
    st.write(f"**Fours :** {fours}")
    st.write(f"**Sixes :** {sixes}")
    st.write(f"**Boundary Runs :** {boundary_runs}")
    st.write(f"**Runs by Running :** {singles}")

    st.markdown("---")

    st.subheader("📊 Match Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Runs", runs)

    with col2:
        st.metric("Wickets", wickets)

    with col3:
        st.metric("Run Rate", f"{run_rate:.2f}")

    st.markdown("---")

    if run_rate >= 10:
        st.success("🔥 Excellent Batting Performance!")

    elif run_rate >= 8:
        st.info("👍 Good Batting Performance!")

    elif run_rate >= 6:
        st.warning("🙂 Average Batting Performance!")

    else:
        st.error("😔 Poor Batting Performance!")

st.markdown("---")
st.caption("Developed using Streamlit 🏏")