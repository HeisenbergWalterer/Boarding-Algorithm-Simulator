from src.algorithms.boarding_strategy import BoardingStrategy
from src.passengers.passenger_behavior_scorer import PassengerBehaviorScorer
from collections import defaultdict


class ImprovedZonedTwoStageStrategy(BoardingStrategy):
    """支持家庭成员分批登机的改进型策略"""

    def __init__(self, zone_count=3, weight_config=None):
        self.zone_count = zone_count
        self.behavior_scorer = PassengerBehaviorScorer(weight_config)

    def organize_passengers(self, passengers, rows, seats_per_row):
        window_seats = {'A', 'F'}
        middle_seats = {'B', 'E'}
        aisle_seats = {'C', 'D'}

        # Step 1: 乘客分区
        def assign_boarding_zone(p):
            zone_size = rows / self.zone_count
            zone_index = int((rows - p.row) / zone_size)
            return min(zone_index + 1, self.zone_count)

        for p in passengers:
            p.boarding_group = assign_boarding_zone(p)

        # Step 2: 按 family_id 分组（None 视为独立个体）
        groups = defaultdict(list)
        for p in passengers:
            fid = getattr(p, 'family_id', None) or f"solo_{p.passenger_id}"
            groups[fid].append(p)

        # Step 3: 排序规则（对 group 使用代表乘客排序）
        def seat_priority(seat):
            if seat in window_seats:
                return 0
            elif seat in middle_seats:
                return 1
            elif seat in aisle_seats:
                return 2
            return 3

        def group_sort_key(group):
            rep = group[0]  # 用组中第一个人代表全组
            return (
                rep.boarding_group,
                -rep.row,
                seat_priority(rep.seat),
                self.behavior_scorer.compute_score(rep, total_rows=rows)
            )

        # Step 4: 排序并展开为乘客列表
        sorted_groups = sorted(groups.values(), key=group_sort_key)

        sorted_passengers = []
        for group in sorted_groups:
            group.sort(key=lambda p: p.seat)
            sorted_passengers.extend(group)

        return sorted_passengers
