from scrape_news import scrape_news
from build_article_database import build_article_database
from generate_summary import generate_summary
from daily_brief import generate_daily_brief

def main():

    scrape_news()

    build_article_database()

    generate_summary()

    generate_daily_brief()

if __name__ == "__main__":
    main()