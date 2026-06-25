import re
import unicodedata

import emoji


class TextCleaner:

    @staticmethod
    def normalize_unicode(text: str) -> str:
        return unicodedata.normalize("NFKC", text)

    @staticmethod
    def remove_urls(text: str) -> str:
        return re.sub(r"http\\S+|www\\S+", "", text)

    @staticmethod
    def remove_extra_spaces(text: str) -> str:
        return " ".join(text.split())

    @staticmethod
    def remove_emojis(text: str) -> str:
        return emoji.replace_emoji(text, "")

    @staticmethod
    def clean(text: str) -> str:

        text = TextCleaner.normalize_unicode(text)
        text = TextCleaner.remove_urls(text)
        text = TextCleaner.remove_emojis(text)
        text = TextCleaner.remove_extra_spaces(text)

        return text.strip()