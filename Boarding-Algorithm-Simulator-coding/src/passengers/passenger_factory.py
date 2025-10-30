import random
from datetime import datetime


class PassengerFactory:
    """乘客工厂类：标准、优先、家庭，完整字段"""

    @staticmethod
    def create_standard_passenger(passenger_id: int, row: int, seat: str, boarding_group: int = 0):
        """创建标准乘客"""
        return {
            'passenger_id': passenger_id,
            'row': row,
            'seat': seat,
            'boarding_group': boarding_group,
            'passenger_type': 'standard',
            'luggage_count': random.randint(0, 2),
            'has_priority': False,
            'family_size': 1,
            'age': random.randint(20, 55),
            'walking_speed': round(random.uniform(0.9, 1.5), 2),  # m/s
            'created_at': datetime.now().isoformat()
        }

    @staticmethod
    def create_priority_passenger(passenger_id: int, row: int, seat: str, boarding_group: int = 0):
        """创建优先乘客"""
        return {
            'passenger_id': passenger_id,
            'row': row,
            'seat': seat,
            'boarding_group': boarding_group,
            'passenger_type': 'priority',
            'luggage_count': random.randint(1, 3),
            'has_priority': True,
            'family_size': 1,
            'age': random.randint(30, 75),
            'walking_speed': round(random.uniform(0.8, 1.4), 2),
            'created_at': datetime.now().isoformat()
        }

    @staticmethod
    def create_family_passenger(passenger_id: int, row: int, seat: str, boarding_group: int = 0, family_size: int = 3, family_id: int = 1):
        """创建家庭乘客"""
        return {
            'passenger_id': passenger_id,
            'row': row,
            'seat': seat,
            'boarding_group': boarding_group,
            'passenger_type': 'family',
            'luggage_count': random.randint(2, 4),
            'has_priority': False,
            'family_size': family_size,
            'family_id': family_id,
            'age': random.randint(25, 50),
            'walking_speed': round(random.uniform(0.6, 1.2), 2),
            'created_at': datetime.now().isoformat()
        }
