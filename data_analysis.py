import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from load_clean import load_data, clean_data

sns.set(style="whitegrid")

# Load and clean the dataset
df = load_data()
if df is not None:
    df_clean = clean_data(df)
    
    year_counts = df_clean['year'].value_counts().sort_index()
    plt.figure(figsize=(8,5))
    plt.bar(year_counts.index, year_counts.values, color='skyblue')
    plt.title("Number of Publications per Year")
    plt.xlabel("Year")
    plt.ylabel("Paper Count")
    plt.show()
    
    top_journals = df_clean['journal'].value_counts().head(10)
    plt.figure(figsize=(8,5))
    sns.barplot(x=top_journals.values, y=top_journals.index, palette='viridis')
    plt.title("Top 10 Journals by Number of Publications")
    plt.xlabel("Number of Papers")
    plt.ylabel("Journal")
    plt.show()
    
    text = " ".join(df_clean['title'].dropna().astype(str))
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.figure(figsize=(15,7))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title("Word Cloud of Paper Titles")
    plt.show()
    
    if 'source_x' in df_clean.columns:
        source_counts = df_clean['source_x'].value_counts()
        plt.figure(figsize=(8,5))
        sns.barplot(x=source_counts.values, y=source_counts.index, palette='coolwarm')
        plt.title("Paper Count by Source")
        plt.xlabel("Number of Papers")
        plt.ylabel("Source")
        plt.show()
