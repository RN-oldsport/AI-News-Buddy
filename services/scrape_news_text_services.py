import requests
from bs4 import BeautifulSoup

def extract_news_text(url: str) -> str:

    # قدم اول: ارسال درخواست به سایت
    response = requests.get(url)
    # قدم دوم: بررسی موفقیت‌آمیز بودن درخواست

    if response.status_code == 200:
        # قدم سوم: تبدیل کدهای سایت به شیء سوپ

        soup = BeautifulSoup(response.text, 'html.parser')

        # قدم چهارم: پیدا کردن تگ حاوی متن اصلی (اینجا باید سفارشی‌سازی شود)
        article_container = soup.find('div', class_='body')

        if article_container:

            paragraphs = article_container.find_all('p')

            clean_texts = []

            # قدم سوم: بررسی تک تک پاراگراف‌ها
            for p in paragraphs:
                text = p.get_text(strip=True)

                # اگر پاراگراف خالی نبود (گاهی تگ‌های p خالی برای فاصله گذاری در سایت‌ها استفاده می‌شوند)
                if text:
                    clean_texts.append(text)

            final_article = '\n\n'.join(clean_texts)

            return final_article
        else:
            return "بخش بدنه مقاله در این صفحه پیدا نشد. لطفاً تگ و کلاس را بررسی کنید."


    else:
        return f"خطا در ارتباط با سایت. کد خطا: {response.status_code}"


# url_to_scrape = "https://www.asriran.com/fa/news/1165687/%D8%B3%D8%B1%DA%AF%DB%8C%D8%AC%D9%87-%D9%82%DB%8C%D9%85%D8%AA%DB%8C-%D8%AF%D8%B1-%D8%A8%D8%A7%D8%B2%D8%A7%D8%B1-%D8%B7%D9%84%D8%A7-%D8%B1%DA%A9%D9%88%D8%AF-%D8%B3%D9%86%DA%AF%DB%8C%D9%86-%D8%AF%D8%B1-%D9%BE%DB%8C-%D9%86%D9%88%D8%B3%D8%A7%D9%86%D8%A7%D8%AA"
# extracted_text = extract_news_text(url_to_scrape)
# print(extracted_text)