import streamlit as st
import plotly.express as px

from src.load_data import load_swe_dataset
from src.preprocess import preprocess
from src.analysis import compute_metrics

st.set_page_config(
    page_title="AI Software Engineering Task Intelligence",
    layout="wide"
)

st.title("AI Software Engineering Task Intelligence Platform")

st.write(
"""
Interactive analytics dashboard for the SWE-Atlas-QnA dataset used
for evaluating AI software engineering agents.
"""
)

# Load dataset
df = load_swe_dataset()
df = preprocess(df)

metrics = compute_metrics(df)

# KPI section
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tasks", metrics["total_tasks"])
col2.metric("Programming Languages", metrics["languages"])
col3.metric("Task Categories", metrics["categories"])
col4.metric("Repositories", metrics["repositories"])

st.divider()

# Language distribution
st.subheader("Programming Language Distribution")

fig = px.histogram(
    df,
    x="language",
    title="Language Distribution in SWE Tasks"
)

st.plotly_chart(fig, use_container_width=True)

# Category analysis
st.subheader("Task Category Distribution")

fig2 = px.histogram(
    df,
    x="category",
    title="Software Engineering Task Categories"
)

st.plotly_chart(fig2, use_container_width=True)

# Prompt complexity
st.subheader("Prompt Complexity Analysis")

fig3 = px.histogram(
    df,
    x="prompt_length",
    title="Prompt Length Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# Task explorer
st.subheader("Software Engineering Task Explorer")

language_filter = st.selectbox(
    "Filter by Programming Language",
    df["language"].unique()
)

filtered = df[df["language"] == language_filter]

row = filtered.sample(1).iloc[0]

st.markdown("### Prompt")

st.write(row["prompt"])

st.markdown("### Reference Answer")

st.success(row["reference_answer"])

st.markdown("### Repository")

st.write(row["repository_url"])