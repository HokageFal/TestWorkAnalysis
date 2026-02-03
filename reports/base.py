from abc import ABC, abstractmethod
from typing import List, Any


class BaseReport(ABC):

    @abstractmethod
    def calculate(self, data) -> List[List[Any]]:
        pass

    @property
    @abstractmethod
    def headers(self) -> List[str]:
        pass
