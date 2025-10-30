from dataclasses import dataclass, field
import random


@dataclass
class Passenger:
    passenger_id: int
    row: int
    seat: str
    boarding_group: int
    passenger_type: str
    luggage_count: int
    has_priority: bool
    family_size: int
    age: int
    walking_speed: float
    created_at: str

    # 可选字段：家庭编号
    family_id: str = field(default=None)

    # 模拟过程中动态赋值
    boarding_time: float = field(default=0)
    seated_time: float = field(default=0)

    def __repr__(self):
        fid = f", Family {self.family_id}" if self.family_id else ""
        return (f"Passenger {self.passenger_id} (Row {self.row}{self.seat}, "
                f"Type: {self.passenger_type}{fid})")

    def calculate_boarding_time(self) -> float:
        """估算登机口通过时间：基础时间 + 行李处理时间"""
        base_time = random.uniform(5, 10)
        luggage_time = self.luggage_count * random.uniform(3, 7)
        return base_time + luggage_time

    def calculate_seating_time(self, airplane) -> float:
        """估算就座耗时：与已有乘客干扰有关"""
        seat_index = airplane.seats_per_row.index(self.seat)
        interference_time = 0

        for i in range(seat_index):
            neighbor_seat = airplane.seats_per_row[i]
            if airplane.seats[(self.row, neighbor_seat)] is not None:
                interference_time += random.uniform(5, 10)

        return interference_time + random.uniform(2, 5)
