from src.algorithms.boarding_strategy import BoardingStrategy


class ZonedTwoStageStrategy(BoardingStrategy):
    """支持动态分区数量的基础两段式登机策略"""

    def organize_passengers(self, passengers, rows, seats_per_row, zone_count=3):
        window_seats = {'A', 'F'}
        middle_seats = {'B', 'E'}
        aisle_seats = {'C', 'D'}

        def assign_boarding_zone(passenger):
            zone_size = rows / zone_count
            zone_index = int((rows - passenger.row) / zone_size)
            return min(zone_index + 1, zone_count)

        for p in passengers:
            p.boarding_group = assign_boarding_zone(p)

        def seat_priority(seat):
            if seat in window_seats:
                return 0
            elif seat in middle_seats:
                return 1
            elif seat in aisle_seats:
                return 2
            return 3

        passengers.sort(key=lambda p: (
            p.boarding_group,
            -p.row,
            seat_priority(p.seat)
        ))

        return passengers
