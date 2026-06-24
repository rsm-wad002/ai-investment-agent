import requests
from bs4 import BeautifulSoup
import pandas as pd
import duckdb

def scrape_news():

    url = "https://www.fool.com/investing-news/"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers
    )

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    data = []

    for a in soup.find_all("a"):

        title = a.get_text(strip=True)
        href = a.get("href")

        if (
            href
            and "/investing/2026/" in href
            and len(title) > 20
        ):
            data.append({
                "title": title,
                "url": href
            })

    df = pd.DataFrame(data)

    df = df.drop_duplicates()

    print(f"Articles Found: {len(df)}")

    df.to_csv(
        "motley_news.csv",
        index=False
    )

    con = duckdb.connect(
        "investment_news.db"
    )

    con.execute("""
    CREATE TABLE IF NOT EXISTS news (
        title TEXT,
        url TEXT
    )
    """)

    con.execute("""
    DELETE FROM news
    """)

    con.register(
        "news_df",
        df
    )

    con.execute("""
    INSERT INTO news (
    title,
    url
    )
    SELECT
        title,
        url
    FROM news_df
    """)

    con.close()

    print("News saved to DuckDB.")


if __name__ == "__main__":
    scrape_news()
