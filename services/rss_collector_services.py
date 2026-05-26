import feedparser
from datetime import datetime

from schemas.news_schema import NewsSchema

'''
اقتصادی:
https://www.asriran.com/fa/rss/1/4
'''


def get_head_news(n: int=10,
                  url: str='https://www.asriran.com/fa/rss/1/4') -> list[dict]:  # Default values

    feed = feedparser.parse(url)
    head_news = []

    if feed.bozo:
        print(f"خطا: {feed.bozo_exception}")
    else:

        i = 0
        for entry in feed.entries:

            if i >= n:
                break

            title = entry.title

            link = entry.link

            summary = entry.get("description")

            if hasattr(entry, 'published_parsed'):
                pub_date = datetime(*entry.published_parsed[:6])
            else:
                pub_date = "نامشخص"

            i += 1

            the_news = NewsSchema(
                title = title,
                link = link,
                summary = summary,
                pub_date = pub_date
            )
            head_news.append(the_news)

    return head_news
