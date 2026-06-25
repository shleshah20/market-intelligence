from src.processing.cleaner import TextCleaner


def test_cleaner():

    text = "Hello 🚀 https://abc.com"

    cleaned = TextCleaner.clean(text)

    assert "https" not in cleaned