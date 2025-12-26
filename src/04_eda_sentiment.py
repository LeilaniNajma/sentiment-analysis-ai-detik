import os
import pandas as pd
import matplotlib.pyplot as plt


def main():
    # Pastikan folder output ada
    os.makedirs("output", exist_ok=True)

    df = pd.read_csv("data/processed/detik_ai_news_sentiment.csv")

    sentiment_counts = df["sentiment_label"].value_counts()

    print("Distribusi Sentimen:")
    print(sentiment_counts)

    plt.figure(figsize=(6, 4))
    plt.bar(sentiment_counts.index, sentiment_counts.values)
    plt.title("Distribusi Sentimen Berita AI di Detik.com")
    plt.xlabel("Sentimen")
    plt.ylabel("Jumlah Berita")
    plt.tight_layout()

    plt.savefig("output/sentiment_distribution.png")
    plt.show()


if __name__ == "__main__":
    main()