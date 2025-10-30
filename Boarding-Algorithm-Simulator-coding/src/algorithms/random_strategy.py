import random

from src.algorithms.boarding_strategy import BoardingStrategy

class RandomStrategy(BoardingStrategy):
    """随机登机策略"""

    def organize_passengers(self, passengers, rows, seats_per_row):
        # 所有乘客在同一组
        for p in passengers:
            p.boarding_group = 1

        # 随机排序
        random.shuffle(passengers)
        return passengers