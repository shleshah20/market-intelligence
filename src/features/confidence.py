class ConfidenceCalculator:

    @staticmethod
    def calculate(tweet):

        score = abs(tweet.signal)

        engagement = (
            tweet.likes +
            tweet.replies +
            tweet.reposts
        )

        confidence = min(
            100,
            score * 20 + engagement * 0.05
        )

        return round(confidence, 2)