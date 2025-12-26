import pandas as pd
import matplotlib.pyplot as plt
import os

def main():
    # Load data
    df = pd.read_csv("data/processed/detik_ai_news_sentiment.csv")

    # Konversi publish_date ke datetime
    df["publish_date"] = pd.to_datetime(df["publish_date"], errors="coerce")

    # Buat kolom bulan
    df["month"] = df["publish_date"].dt.to_period("M").astype(str)

    # Hitung jumlah sentimen per bulan
    trend = df.groupby(["month", "sentiment_label"]).size().unstack(fill_value=0)

    # Buat folder output jika belum ada
    os.makedirs("output", exist_ok=True)

    # Plot tren
    trend.plot(marker="o", figsize=(10, 5))
    plt.title("Tren Sentimen Pemberitaan AI dari Waktu ke Waktu")
    plt.xlabel("Bulan")
    plt.ylabel("Jumlah Berita")
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Simpan grafik
    plt.savefig("output/sentiment_trend.png")
    plt.close()

    print("Grafik tren sentimen berhasil disimpan di output/sentiment_trend.png")

if __name__ == "__main__":
    main()
