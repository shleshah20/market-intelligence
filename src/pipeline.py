from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import perf_counter
from typing import List

from tqdm import tqdm

from src.features.confidence import ConfidenceCalculator
from src.features.signal_engine import SignalEngine
from src.models.tweet import Tweet
from src.processing.cleaner import TextCleaner
from src.processing.deduplicator import Deduplicator
from src.storage.parquet_manager import ParquetManager
from src.utils.logger import logger


class Pipeline:

    def __init__(self, workers: int = 4):

        self.cleaner = TextCleaner()
        self.deduplicator = Deduplicator()
        self.signal_engine = SignalEngine()

        self.workers = workers

        self.stats = {
            "input_records": 0,
            "processed_records": 0,
            "duplicates_removed": 0,
            "errors": 0,
            "records_saved": 0,
            "processing_time": 0.0
        }

    def process_tweet(self, tweet: Tweet):

        try:

            # Clean text
            tweet.content = self.cleaner.clean(tweet.content)

            # Remove duplicates
            if self.deduplicator.is_duplicate(tweet.content):
                return None

            # Generate trading signal
            tweet.signal = self.signal_engine.score(tweet.content)

            # Confidence score
            tweet.confidence = ConfidenceCalculator.calculate(tweet)

            return tweet

        except Exception as e:

            logger.exception(f"Error processing tweet: {e}")

            self.stats["errors"] += 1

            return None

    def run(self, tweets: List[Tweet]) -> List[Tweet]:

        logger.info("Pipeline started")

        start = perf_counter()

        self.stats["input_records"] += len(tweets)

        processed = []

        with ThreadPoolExecutor(max_workers=self.workers) as executor:

            results = executor.map(
                self.process_tweet,
                tweets
            )

            for result in tqdm(results,
                               total=len(tweets),
                               desc="Processing Tweets"):

                if result is None:

                    self.stats["duplicates_removed"] += 1

                    continue

                processed.append(result)

        self.stats["processed_records"] += len(processed)

        self.stats["processing_time"] += (
            perf_counter() - start
        )

        logger.success(
            f"Processed {len(processed)} tweets successfully"
        )

        return processed

    def save(self, tweets: List[Tweet], filename):

        filename = Path(filename)

        filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        ParquetManager.save(
            tweets,
            filename
        )

        self.stats["records_saved"] += len(tweets)

        logger.success(
            f"Saved {len(tweets)} records to {filename}"
        )

    def load(self, filename):

        return ParquetManager.load(filename)

    def summary(self):

        summary = {
            "input_records": self.stats["input_records"],
            "processed_records": self.stats["processed_records"],
            "duplicates_removed": self.stats["duplicates_removed"],
            "records_saved": self.stats["records_saved"],
            "errors": self.stats["errors"],
            "processing_time": round(
                self.stats["processing_time"],
                2
            )
        }

        print(summary)

        return summary
    def reset(self):

        self.stats = {
            "input_records": 0,
            "processed_records": 0,
            "duplicates_removed": 0,
            "errors": 0,
            "records_saved": 0,
            "processing_time": 0.0
        }