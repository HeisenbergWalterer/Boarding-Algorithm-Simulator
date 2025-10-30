from src.algorithms.boarding_strategy import BoardingStrategy


class BackToFrontStrategy(BoardingStrategy):
    """从后排到前排分组依次登机策略"""

    def __init__(self, group_count: int = 3):
        self.group_count = group_count

    def organize_passengers(self, passengers, rows, seats_per_row):
        # Step 1: 计算每组的行数范围（分组数量可调）
        group_size = rows // self.group_count

        for p in passengers:
            # 计算 p 所在的分组（后排分在 group 1，前排是最大编号）
            group_index = (rows - p.row) // group_size
            group_index = min(group_index, self.group_count - 1)
            p.boarding_group = group_index + 1  # boarding_group 从 1 开始

        # Step 2: 排序规则：先按 boarding_group，再按从后到前的行号
        passengers.sort(key=lambda p: (p.boarding_group, -p.row))

        return passengers
