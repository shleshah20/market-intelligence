from textblob import TextBlob


class SentimentAnalyzer:

    @staticmethod
    def polarity(text: str):

        blob = TextBlob(text)

        return blob.sentiment.polarity

    @staticmethod
    def subjectivity(text: str):

        blob = TextBlob(text)

        return blob.sentiment.subjectivity