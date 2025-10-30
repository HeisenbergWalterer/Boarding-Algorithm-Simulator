from src.algorithms.boarding_strategy import BoardingStrategy


class WindowMiddleAisleStrategy(BoardingStrategy):
    """窗口-中间-过道策略"""

    def organize_passengers(self, passengers, rows, seats_per_row):
        # 定义座位类型
        window_seats = {seats_per_row[0], seats_per_row[-1]}
        aisle_seats = {seats_per_row[1], seats_per_row[-2]} if len(seats_per_row) > 2 else set()
        middle_seats = set(seats_per_row) - window_seats - aisle_seats

        # 分配组别
        for p in passengers:
            if p.seat in window_seats:
                p.boarding_group = 1  # 窗口先登机
            elif p.seat in middle_seats:
                p.boarding_group = 2
            else:
                p.boarding_group = 3  # 过道最后

        # 按组和排数排序
        passengers.sort(key=lambda p: (p.boarding_group, p.row))
        return passengers