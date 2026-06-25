import requests

from datetime import datetime

from src.models.tweet import Tweet

URL = "https://api.stocktwits.com/api/2/streams/symbol/AAPL.json"

def collect():

    r = requests.get(URL)

    data = r.json()

    tweets=[]

    for item in data["messages"]:

        tweets.append(

            Tweet(

                id=str(item["id"]),

                text=item["body"],

                username=item["user"]["username"],

                created_at=datetime.fromisoformat(

                    item["created_at"].replace("Z","+00:00")

                ),

                likes=item["likes"]["total"],

                replies=0,

                reposts=0,

                source="stocktwits",

                symbol="AAPL"

            )

        )

    return tweets