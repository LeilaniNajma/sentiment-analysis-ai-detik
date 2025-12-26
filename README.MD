# Sentiment Analysis AI News Detik.com

Proyek ini bertujuan untuk menganalisis sentimen pemberitaan terkait Artificial Intelligence (AI) pada media online Detik.com menggunakan teknik web crawling dan analisis sentimen berbasis leksikon.

## Sumber Data
Data diperoleh melalui proses web crawling dari halaman berita Detik.com dengan tag:
- Artificial Intelligence
- ChatGPT

Total data yang digunakan sebanyak 67 artikel berita.

## Tahapan Penelitian
1. Web crawling berita AI dari Detik.com
2. Penyimpanan data mentah dalam format CSV
3. Pra-pemrosesan teks (cleaning, case folding, stopwords)
4. Analisis sentimen berbasis leksikon
5. Klasifikasi sentimen (positif, negatif, netral)
6. Eksplorasi dan visualisasi data (EDA)

## Teknik Analisis
Analisis sentimen dilakukan menggunakan pendekatan lexicon-based sentiment analysis tanpa data latih. Setiap artikel diklasifikasikan berdasarkan skor kata positif dan negatif pada konten berita.

## Output
- Dataset hasil crawling
- Dataset hasil preprocessing
- Visualisasi distribusi sentimen
- Wordcloud kata dominan
- Tren sentimen berdasarkan waktu

## Tools
- Python
- BeautifulSoup
- Pandas
- Matplotlib
- WordCloud