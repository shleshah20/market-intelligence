from abc import ABC, abstractmethod
from typing import List

from src.models.tweet import Tweet


class BaseCollector(ABC):

    @abstractmethod
    def collect(self) -> List[Tweet]:
        """Return a list of Tweet objects."""
        pass