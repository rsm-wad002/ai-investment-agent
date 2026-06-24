import duckdb
from openai import OpenAI

def generate_daily_brief():


    client = OpenAI(
        api_key="YOUR_API_KEY"
    )

    con = duckdb.connect(
        "investment_news.db"
    )

    rows = con.execute("""
    SELECT summary
    FROM news
    WHERE summary IS NOT NULL
    """).fetchall()

    con.close()

    if len(rows) == 0:
        print("No summaries found.")
        return

    all_summaries = "\n\n".join(
        [r[0] for r in rows]
    )

    prompt = f"""
    ```

    You are a senior investment strategist.

    Based on the following news summaries:

    {all_summaries}

    Generate a Daily Market Brief with:

    1. Major Market Themes
    2. AI Sector Developments
    3. Semiconductor Sector Developments
    4. Key Risks
    5. Stocks to Watch

    Use concise bullet points.
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    daily_brief = response.output_text

    print(daily_brief)

    with open(
        "daily_brief.md",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(daily_brief)

    print("Daily brief saved.")

if __name__ == "__main__":
    generate_daily_brief()
