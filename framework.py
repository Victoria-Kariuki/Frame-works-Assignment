import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# --- Title & Description ---
st.title("CORD-19 Research Papers Dashboard 📊")
st.write("""
This app explores COVID-19 research metadata from the **CORD-19 dataset**.
You can explore publication trends, top journals, and word frequencies in titles.
""")

# --- Load Dataset ---
uploaded_file = st.file_uploader("📂 Upload metadata.csv file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, low_memory=False, encoding='latin1')
    st.subheader("📋 Sample Data")
    st.write(df.head())

    # --- Data Cleaning ---
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].astype(str).apply(lambda x: len(x.split()))

    # --- Sidebar Controls ---
    st.sidebar.header("Filters")
    years = sorted(df['year'].dropna().unique())
    selected_year = st.sidebar.selectbox("Select a Year", options=years)
    selected_data = df[df['year'] == selected_year]

    # --- Visualizations ---
    st.subheader(f"📆 Publications in {selected_year}")
    st.bar_chart(selected_data['journal'].value_counts().head(10))

    st.subheader("🕒 Publications Over Time")
    yearly_counts = df['year'].value_counts().sort_index()
    st.line_chart(yearly_counts)

    # --- Word Cloud ---
    st.subheader("☁️ Word Cloud of Paper Titles")
    text = " ".join(df['title'].dropna().astype(str))
    wc = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.imshow(wc, interpolation='bilinear')
    plt.axis("off")
    st.pyplot(plt)
else:
    st.info("👆 Upload the `metadata.csv` file to begin.")
