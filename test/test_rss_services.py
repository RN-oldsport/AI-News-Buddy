from services import rss_services

def test_get_news():

    rss_dict = rss_services.get_head_news()

    assert len(rss_dict) == 10