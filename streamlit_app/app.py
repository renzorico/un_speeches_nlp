import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ---- PAGE CONFIG ----
st.set_page_config(page_title="UN Speech Explorer", layout="wide")

# ---- LOAD DATA ----
@st.cache_data
def load_data():
    project_root = Path(__file__).parents[1]
    df = pd.read_parquet(project_root / "data" / "processed" / "un_speeches_bertopic_labeled.parquet")
    trends = pd.read_csv(project_root / "data" / "processed" / "bertopic_trends.csv")
    return df, trends

df, trends = load_data()

# ---- SIDEBAR ----
st.sidebar.title("Filters")
year = st.sidebar.slider("Year", int(df.year.min()), int(df.year.max()), 2020)
country = st.sidebar.selectbox("Country", sorted(df.country.unique()))

# ---- MAIN ----
st.title("🌐 UN Speech Explorer (1946–2024)")
st.markdown("Explore sentiment, topics, and keywords in UN General Debate speeches.")

filtered = df[(df.year == year) & (df.country == country)]
if not filtered.empty:
    st.subheader(f"Speech — {country} ({year})")
    st.write(filtered.iloc[0].lemma_text[:1500] + "...")
    st.info(f"Dominant topic: **{filtered.iloc[0].bertopic_label}**")

# ---- TOPIC TRENDS ----
st.subheader("Topic Trends Over Time")
fig = px.area(trends, x="Timestamp", y="Frequency", color="Topic",
              title="Evolution of Topics in UN Speeches")
st.plotly_chart(fig, use_container_width=True)
