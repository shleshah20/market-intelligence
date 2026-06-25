import matplotlib.pyplot as plt
from pathlib import Path

FIGURE_DIR = Path("reports/figures")
FIGURE_DIR.mkdir(parents=True, exist_ok=True)
class Plotter:

    @staticmethod
    def plot_top_hashtags(hashtags):

        from collections import Counter

        counter = Counter(hashtags)

        names = list(counter.keys())
        values = list(counter.values())

        plt.figure(figsize=(8,5))

        plt.bar(names, values)

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.savefig(
            FIGURE_DIR / "signal_distribution.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()

    @staticmethod
    def plot_signal_distribution(scores):

        plt.figure(figsize=(8, 5))

        plt.hist(scores, bins=10)

        plt.title("Trading Signal Distribution")

        plt.xlabel("Signal Score")

        plt.ylabel("Count")

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            FIGURE_DIR / "signal_distribution.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()

    @staticmethod
    def plot_sentiment(sentiments):

        plt.figure(figsize=(8, 5))

        plt.hist(sentiments, bins=10)

        plt.title("Sentiment Distribution")

        plt.xlabel("Sentiment")

        plt.ylabel("Count")

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            FIGURE_DIR / "signal_distribution.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()

    @staticmethod
    def plot_confidence(confidences):

        plt.figure(figsize=(8,5))

        plt.hist(confidences, bins=20)

        plt.title("Confidence Distribution")

        plt.xlabel("Confidence")

        plt.ylabel("Tweets")

        plt.tight_layout()

        plt.savefig(
            FIGURE_DIR / "signal_distribution.png",
            dpi=300,
            bbox_inches="tight"
        )


        plt.show()
