from src.algorithms.boarding_strategy import BoardingStrategy


class FrontToBackStrategy(BoardingStrategy):
    """从前到后登机策略"""

    def organize_passengers(self, passengers, rows, seats_per_row):
        # 分组逻辑
        group_size = rows // 3
        for p in passengers:
            if p.row <= group_size:
                p.boarding_group = 1
            elif p.row <= 2 * group_size:
                p.boarding_group = 2
            else:
                p.boarding_group = 3

        # 排序逻辑
        passengers.sort(key=lambda p: (p.boarding_group, p.row))
        return passengers