import yfinance as yf

from src.models.tweet import Tweet

def collect_news(symbol):

    stock = yf.Ticker(symbol)

    tweets=[]

    for news in stock.news:

        tweets.append(

            Tweet(

                id=str(news["uuid"]),

                text=news["title"],

                username=news["publisher"],

                created_at=news["providerPublishTime"],

                likes=0,

                replies=0,

                reposts=0,

                source="yahoo",

                symbol=symbol

            )

        )

    return tweets