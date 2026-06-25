from datetime import datetime

from src.models.tweet import Tweet
from src.storage.parquet_manager import ParquetManager


def test_parquet():

    tweet = Tweet(
        username="demo",
        timestamp=datetime.now(),
        content="Hello"
    )

    ParquetManager.save([tweet], "test.parquet")

    df = ParquetManager.load("test.parquet")

    assert len(df) == 1