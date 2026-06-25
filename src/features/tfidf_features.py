from sklearn.feature_extraction.text import TfidfVectorizer


class TFIDFFeatures:

    def __init__(self):

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=5000,
            ngram_range=(1, 2)
        )

    def fit_transform(self, texts):

        matrix = self.vectorizer.fit_transform(texts)

        return matrix

    def get_feature_names(self):

        return self.vectorizer.get_feature_names_out()