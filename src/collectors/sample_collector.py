from datetime import datetime

from src.collectors.base_collector import BaseCollector
from src.models.tweet import Tweet


class SampleCollector(BaseCollector):

    def collect(self):

        return [
            Tweet(
                username="user1",
                timestamp=datetime.now(),
                content="NIFTY breakout! Buy above 25000",
                hashtags=["nifty50"],
                likes=120,
                replies=15,
                reposts=25,
                views=5000,
                source="sample"
            )
        ]