from src.models.reddit import collect_posts
from src.models.stocktwits import collect
from src.models.yahoo_news import collect_news

class Collector:

    @staticmethod
    def collect():

        tweets=[]

        tweets.extend(collect_posts("stocks",200))

        tweets.extend(collect_posts("investing",200))

        tweets.extend(collect())

        tweets.extend(collect_news("AAPL"))

        tweets.extend(collect_news("MSFT"))

        return tweets