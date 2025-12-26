import pandas as pd

# -----------------------------
# KAMUS SENTIMEN SEDERHANA (ID)
# -----------------------------
POSITIVE_WORDS = set([
    "baik", "positif", "meningkat", "aman", "membantu", "bermanfaat",
    "sukses", "optimis", "maju", "berkembang", "peluang", "efisien",
    "inovasi", "cerdas", "mudah", "cepat"
])

NEGATIVE_WORDS = set([
    "buruk", "negatif", "turun", "ancaman", "phk", "sulit", "gagal",
    "pengangguran", "terancam", "krisis", "risiko", "menurun",
    "masalah", "ketat", "bingung", "takut"
])

# -----------------------------
# HITUNG SKOR SENTIMEN
# -----------------------------
def calculate_sentiment(text):
    if pd.isna(text):
        return 0, "netral"

    words = text.split()

    positive_score = sum(1 for w in words if w in POSITIVE_WORDS)
    negative_score = sum(1 for w in words if w in NEGATIVE_WORDS)

    score = positive_score - negative_score

    if score > 0:
        label = "positif"
    elif score < 0:
        label = "negatif"
    else:
        label = "netral"

    return score, label

# -----------------------------
# MAIN PROCESS
# -----------------------------
def main():
    input_path = "data/processed/detik_ai_news_clean.csv"
    output_path = "data/processed/detik_ai_news_sentiment.csv"

    df = pd.read_csv(input_path)

    sentiment_results = df["content_clean"].apply(calculate_sentiment)

    df["sentiment_score"] = sentiment_results.apply(lambda x: x[0])
    df["sentiment_label"] = sentiment_results.apply(lambda x: x[1])

    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("Analisis sentimen selesai!")
    print(f"Hasil disimpan di: {output_path}")
    print(df["sentiment_label"].value_counts())

if __name__ == "__main__":
    main()