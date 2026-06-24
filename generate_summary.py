import duckdb
from openai import OpenAI

def generate_summary():

    client = OpenAI(
    api_key="API_KEY"
)

    con = duckdb.connect(
        "investment_news.db"
    )

    try:
        con.execute("""
        ALTER TABLE news
        ADD COLUMN summary TEXT
        """)
    except:
        pass

    rows = con.execute("""
    SELECT
        rowid,
        title,
        article_text
    FROM news
    """).fetchall()

    for row_id, title, article_text in rows:

        if not article_text:
            continue

        prompt = f"""
    ```

    You are an equity research analyst.

    Article Title:
    {title}

    Article:
    {article_text}

    Provide:

    1. Key Development
    2. Business Impact
    3. Risks
    4. Investment Implications

    Keep the answer concise.
    """

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        summary = response.output_text

        con.execute(
            """
            UPDATE news
            SET summary = ?
            WHERE rowid = ?
            """,
            [summary, row_id]
        )

        print("Summarized:", title)

    con.close()

if __name__ == "__main__":
    generate_summary()
