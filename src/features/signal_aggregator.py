from statistics import mean


class SignalAggregator:

    @staticmethod
    def aggregate(tweets):

        if not tweets:
            return {}

        signals = [t.signal for t in tweets]

        return {
            "average_signal": round(mean(signals), 2),
            "max_signal": max(signals),
            "min_signal": min(signals),
            "bullish": len([s for s in signals if s > 0]),
            "bearish": len([s for s in signals if s < 0]),
            "neutral": len([s for s in signals if s == 0])
        }