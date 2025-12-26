import requests
from bs4 import BeautifulSoup
import pandas as pd
from tqdm import tqdm
import time

BASE_URLS = [
    "https://www.detik.com/tag/artificial-intelligence",
    "https://www.detik.com/tag/chatgpt"
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

def get_article_links(pages=6, max_links=70):
    links = set()

    for base_url in BASE_URLS:
        for page in range(1, pages + 1):
            url = f"{base_url}?page={page}"
            try:
                res = requests.get(url, headers=HEADERS, timeout=10)
                soup = BeautifulSoup(res.text, "lxml")

                for a in soup.find_all("a", href=True):
                    href = a["href"]

                    if (
                        "detik.com" in href
                        and "/d-" in href
                        and "video" not in href
                        and "foto" not in href
                        and "live" not in href
                    ):
                        links.add(href)

                    if len(links) >= max_links:
                        return list(links)

                time.sleep(1)

            except Exception as e:
                print(f"Gagal mengambil halaman {url}: {e}")

    return list(links)


def crawl_article(url):
    try:
        res = requests.get(url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(res.text, "lxml")

        title_tag = soup.find("h1")
        title = title_tag.get_text(strip=True) if title_tag else None

        date_tag = soup.find("meta", {"name": "publishdate"})
        publish_date = date_tag["content"] if date_tag else None

        content_div = soup.find("div", class_="detail__body-text")
        if not content_div:
            return None

        paragraphs = content_div.find_all("p")
        content = " ".join(p.get_text(strip=True) for p in paragraphs)

        return {
            "url": url,
            "title": title,
            "publish_date": publish_date,
            "content": content
        }

    except Exception as e:
        print(f"Error crawling {url}: {e}")
        return None


def main():
    print("Mengambil daftar link berita AI dari 2 tag...")
    links = get_article_links(pages=6, max_links=70)
    print(f"Total link unik ditemukan: {len(links)}")

    data = []
    for link in tqdm(links, desc="Crawling artikel"):
        article = crawl_article(link)
        if article:
            data.append(article)
        time.sleep(1)

    df = pd.DataFrame(data)
    df.to_csv("data/raw/detik_ai_news.csv", index=False, encoding="utf-8-sig")
    print("Selesai! Data disimpan di data/raw/detik_ai_news.csv")


if __name__ == "__main__":
    main()