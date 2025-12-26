import pandas as pd
import re
import os

# -----------------------------
# STOPWORDS MANUAL (ID)
# -----------------------------
STOPWORDS = set([
    "yang", "dan", "di", "ke", "dari", "pada", "adalah", "itu", "ini",
    "untuk", "dengan", "sebagai", "oleh", "karena", "atau", "juga",
    "akan", "dalam", "tidak", "ada", "sudah", "saat", "lebih",
    "bisa", "masih", "agar", "hingga", "namun", "jadi", "kita",
    "mereka", "ia", "kami", "aku", "anda", "para"
])

# -----------------------------
# CLEANING FUNCTION
# -----------------------------
def clean_text(text):
    if pd.isna(text):
        return ""

    text = text.lower()

    # hapus frasa tidak relevan khas website berita
    text = re.sub(r"scroll to continue with content", "", text)
    text = re.sub(r"advertisement", "", text)
    text = re.sub(r"baca artikel selengkapnya", "", text)

    # cleaning umum
    text = re.sub(r"http\S+", "", text)        # hapus URL
    text = re.sub(r"\d+", "", text)             # hapus angka
    text = re.sub(r"[^\w\s]", "", text)         # hapus tanda baca
    text = re.sub(r"\s+", " ", text).strip()    # rapikan spasi

    words = text.split()
    words = [w for w in words if w not in STOPWORDS]

    return " ".join(words)

# -----------------------------
# MAIN PROCESS
# -----------------------------
def main():
    input_path = "data/raw/detik_ai_news.csv"
    output_path = "data/processed/detik_ai_news_clean.csv"

    os.makedirs("data/processed", exist_ok=True)

    df = pd.read_csv(input_path)

    # hapus duplikat & data kosong
    df = df.drop_duplicates(subset="content")
    df = df.dropna(subset=["content"])

    # cleaning text
    df["content_clean"] = df["content"].apply(clean_text)

    # simpan hasil
    df[["url", "title", "publish_date", "content_clean"]].to_csv(
        output_path, index=False, encoding="utf-8-sig"
    )

    print("Preprocessing selesai!")
    print(f"Data bersih disimpan di: {output_path}")
    print(f"Total data akhir: {len(df)}")

if __name__ == "__main__":
    main()