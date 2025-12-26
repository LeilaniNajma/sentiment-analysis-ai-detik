import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import os

def main():
    # Load data hasil sentiment
    df = pd.read_csv("data/processed/detik_ai_news_sentiment.csv")

    # Gabungkan semua teks content_clean
    text = " ".join(df["content_clean"].dropna().astype(str))

    # Buat folder output jika belum ada
    os.makedirs("output", exist_ok=True)

    # Generate wordcloud
    wordcloud = WordCloud(
        width=1200,
        height=600,
        background_color="white",
        collocations=False
    ).generate(text)

    # Plot
    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud)
    plt.axis("off")

    # Simpan hasil
    plt.savefig("output/wordcloud.png", bbox_inches="tight")
    plt.close()

    print("Wordcloud berhasil disimpan di output/wordcloud.png")

if __name__ == "__main__":
    main()
