import hashlib


class Deduplicator:

    def __init__(self):

        self.seen = set()

    def is_duplicate(self, text: str):

        h = hashlib.md5(
            text.encode("utf-8")
        ).hexdigest()

        if h in self.seen:
            return True

        self.seen.add(h)

        return False