from src.features.sentiment import SentimentAnalyzer


class SignalEngine:

    POSITIVE = {
        "buy",
        "bullish",
        "breakout",
        "support",
        "target",
        "long",
        "rally"
    }

    NEGATIVE = {
        "sell",
        "bearish",
        "short",
        "crash",
        "resistance",
        "fall",
        "dump"
    }

    def score(self, text):

        text_lower = text.lower()

        positive = sum(
            word in text_lower
            for word in self.POSITIVE
        )

        negative = sum(
            word in text_lower
            for word in self.NEGATIVE
        )

        sentiment = SentimentAnalyzer.polarity(text)

        score = (
            positive * 2
            - negative * 2
            + sentiment
        )

        return round(score, 2)