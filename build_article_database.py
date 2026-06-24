import duckdb
import requests
from bs4 import BeautifulSoup

def build_article_database():
    con = duckdb.connect(
        "investment_news.db"
    )

    try:
        con.execute("""
        ALTER TABLE news
        ADD COLUMN article_text TEXT
        """)
    except:
        pass

    rows = con.execute("""
    SELECT rowid, url
    FROM news
    """).fetchall()
    print("Rows Found:", len(rows))
    for row_id, url in rows:

        full_url = "https://www.fool.com" + url

        try:

            response = requests.get(
                full_url,
                headers={
                    "User-Agent": "Mozilla/5.0"
                }
            )

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            paragraphs = []

            for p in soup.find_all("p"):

                text = p.get_text(
                    strip=True
                )

                if len(text) > 50:
                    paragraphs.append(text)

            article_text = "\n".join(
                paragraphs[:30]
            )

            con.execute(
                """
                UPDATE news
                SET article_text = ?
                WHERE rowid = ?
                """,
                [article_text, row_id]
            )

            print(
                f"Saved article {row_id}"
            )

        except Exception as e:

            print(
                f"Error on article {row_id}: {e}"
            )

    con.close()
if __name__ == "__main__":
    build_article_database()