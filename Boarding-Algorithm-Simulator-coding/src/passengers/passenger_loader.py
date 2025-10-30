import csv
from typing import List
from src.passengers.passenger import Passenger


class PassengerLoader:
    """乘客数据加载器"""

    @staticmethod
    def load_from_csv(filename: str) -> List[Passenger]:
        passengers = []

        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                passenger = Passenger(
                    passenger_id=int(row['passenger_id']),
                    row=int(row['row']),
                    seat=row['seat'],
                    boarding_group=int(row['boarding_group']),
                    passenger_type=row['passenger_type'],
                    luggage_count=int(row['luggage_count']),
                    has_priority=row['has_priority'].lower() == 'true',
                    family_size=int(row['family_size']),
                    age=int(row.get('age', 35)),  # 默认35岁
                    walking_speed=float(row.get('walking_speed', 1.0)),
                    created_at=row['created_at'],
                    family_id=row.get('family_id') or None
                )
                passengers.append(passenger)

        return passengers
