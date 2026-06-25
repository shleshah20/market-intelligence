from pathlib import Path

from src.collectors.sample_collector import SampleCollector
from src.pipeline import Pipeline
from src.features.tfidf_features import TFIDFFeatures
from src.visualization.plots import Plotter
from src.processing.batch_processor import batch
from src.reports.report_generator import ReportGenerator
from src.utils.system_monitor import SystemMonitor
from src.models.collectors import Collector

def print_summary(processed):
    print("\n" + "=" * 60)
    print("MARKET INTELLIGENCE SUMMARY")
    print("=" * 60)

    print(f"Total Processed Tweets : {len(processed)}")

    if not processed:
        print("No tweets available.")
        return

    print("\nProcessed Tweets")
    print("-" * 60)

    for i, tweet in enumerate(processed, start=1):
        print(f"{i}. @{tweet.username}")
        print(f"   Signal : {tweet.signal}")
        print(f"   Text   : {tweet.content}")
        print()


def main():

    print("\nStarting Market Intelligence Pipeline...\n")

    collector = SampleCollector()

    tweets = collector.collect()

    print(f"Collected {len(tweets)} tweets")

    pipeline = Pipeline()

    processed = []
    BATCH_SIZE = 500

    for chunk in batch(tweets, BATCH_SIZE):

        processed.extend(
            pipeline.run(chunk)
        )

    pipeline.save(
        processed,
        "data/processed/tweets.parquet"
    )

    pipeline.summary()

    summary = pipeline.summary()

    ReportGenerator.save(
        summary,
        "reports/json/processing_report.json"
    )
    texts = [tweet.content for tweet in processed]

    if texts:

        tfidf = TFIDFFeatures()

        matrix = tfidf.fit_transform(texts)

        print("\nTF-IDF Information")
        print("-" * 40)
        print("Matrix Shape :", matrix.shape)
        print("Features :")

        for feature in tfidf.get_feature_names():
            print(feature)

    scores = [tweet.signal for tweet in processed]

    if scores:
        Plotter.plot_signal_distribution(scores)

    print_summary(processed)

    print("\nPipeline Completed Successfully.")


if __name__ == "__main__":
    main()
    print(
        f"Memory Usage : "
        f"{SystemMonitor.memory()} MB"
    )

    print(
        f"CPU Usage : "
        f"{SystemMonitor.cpu()} %"
    )
