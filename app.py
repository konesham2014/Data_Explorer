import streamlit as st
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import seaborn as sns
from load_clean import load_data, clean_data

sns.set(style="whitegrid")

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# Load and clean data
df = load_data()
if df is not None:
    df_clean = clean_data(df)

    years = df_clean['year'].dropna().astype(int)
    year_min = int(years.min())
    year_max = int(years.max())
    selected_years = st.sidebar.slider("Select year range", year_min, year_max, (year_min, year_max))

    df_filtered = df_clean[(df_clean['year'] >= selected_years[0]) & (df_clean['year'] <= selected_years[1])]

    st.write("Sample of filtered data:")
    st.dataframe(df_filtered.head())

    year_counts = df_filtered['year'].value_counts().sort_index()
    fig, ax = plt.subplots()
    ax.bar(year_counts.index, year_counts.values, color='skyblue')
    ax.set_title("Number of Publications per Year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Paper Count")
    st.pyplot(fig)

    text = " ".join(df_filtered['title'].dropna().astype(str))
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    fig_wc, ax_wc = plt.subplots(figsize=(15,7))
    ax_wc.imshow(wordcloud, interpolation='bilinear')
    ax_wc.axis('off')
    st.pyplot(fig_wc)
