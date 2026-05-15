import feedparser
from datetime import datetime

'''
اقتصادی:
https://www.asriran.com/fa/rss/1/4
'''


def get_head_news(n: int=10,
                  url: str='https://www.asriran.com/fa/rss/1/4') -> list[dict]:  # Default values

    feed = feedparser.parse(url)

    if feed.bozo:
        print(f"خطا: {feed.bozo_exception}")
    else:

        head_news = []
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

            head_news.append({
                'title': title,
                'link': link,
                'summary': summary,
                'pub_date': pub_date,
            })

    return head_news
