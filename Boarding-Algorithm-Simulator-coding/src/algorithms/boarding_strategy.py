from abc import ABC, abstractmethod
import random


class BoardingStrategy(ABC):
    """登机策略抽象基类"""

    @abstractmethod
    def organize_passengers(self, passengers, rows, seats_per_row):
        """组织乘客登机顺序"""
        pass