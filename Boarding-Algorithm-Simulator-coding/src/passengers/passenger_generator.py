import random
import csv
from datetime import datetime
from typing import List, Dict
import matplotlib.pyplot as plt
from pylab import mpl
from matplotlib.patches import Rectangle

from src.passengers.passenger_factory import PassengerFactory


class PassengerGenerator:
    """乘客数据生成器，支持精确比例、家庭连座、优先排限制、行为字段"""

    def __init__(self, rows: int = 30, seats_per_row: List[str] = ['A', 'B', 'C', 'D', 'E', 'F']):
        self.rows = rows
        self.seats_per_row = seats_per_row
        self.total_seats = rows * len(seats_per_row)

    def generate_passenger_data(self, passenger_types: Dict[str, float] = None) -> List[Dict]:
        if passenger_types is None:
            passenger_types = {'standard': 1.0}

        if not 0.99 <= sum(passenger_types.values()) <= 1.01:
            raise ValueError("乘客类型概率总和必须为1")

        # 计算各类乘客数量
        type_counts = {
            p_type: int(self.total_seats * prob)
            for p_type, prob in passenger_types.items()
        }
        # 最后一个类型补足
        assigned_total = sum(type_counts.values())
        if assigned_total < self.total_seats:
            last_key = list(passenger_types.keys())[-1]
            type_counts[last_key] += self.total_seats - assigned_total

        # 初始化座位图
        seat_map = {
            row: [seat for seat in self.seats_per_row]
            for row in range(1, self.rows + 1)
        }

        passengers = []
        passenger_id = 1
        family_id = 1

        # 优先乘客只允许出现在前 10% 的排
        priority_row_limit = max(1, int(self.rows * 0.10))
        priority_rows = set(range(1, priority_row_limit + 1))
        non_priority_rows = list(range(priority_row_limit + 1, self.rows + 1))

        # ---- 1. 生成优先乘客（仅在前排）
        for row in priority_rows:
            for seat in seat_map[row][:]:
                if type_counts["priority"] <= 0:
                    break
                passenger = PassengerFactory.create_priority_passenger(passenger_id, row, seat)
                passenger["age"] = random.randint(30, 75)
                passenger["walking_speed"] = round(random.uniform(0.8, 1.3), 2)
                passenger["created_at"] = datetime.now().isoformat()
                passengers.append(passenger)
                seat_map[row].remove(seat)
                passenger_id += 1
                type_counts["priority"] -= 1

        # ---- 2. 生成家庭乘客（避开前排）
        while type_counts.get("family", 0) >= 2:
            max_group_size = min(type_counts["family"], 4)
            if max_group_size==1:
                type_counts["family"]-=1
                type_counts["standard"]+=1
                break
            family_size = random.randint(2, max_group_size)  # ✅ 至少为2
            assigned = False
            random.shuffle(non_priority_rows)
            for row in non_priority_rows:
                seats = seat_map[row]
                if len(seats) >= family_size:
                    possible_indices = list(range(len(seats) - family_size + 1))
                    random.shuffle(possible_indices)  # 打乱起始点顺序
                    for i in possible_indices:
                        group = seats[i:i + family_size]
                        if self._are_adjacent(group):
                            for seat in group:
                                passenger = PassengerFactory.create_family_passenger(passenger_id, row, seat)
                                passenger["family_size"] = family_size
                                passenger["family_id"] = family_id
                                passenger["age"] = random.randint(25, 50)
                                passenger["walking_speed"] = round(random.uniform(0.6, 1.2), 2)
                                passenger["created_at"] = datetime.now().isoformat()
                                # 若分配在前排，也标记为优先
                                if row in priority_rows:
                                    passenger["has_priority"] = True
                                    passenger["passenger_type"] = "priority"
                                passengers.append(passenger)
                                seat_map[row].remove(seat)
                                passenger_id += 1
                            family_id += 1
                            type_counts["family"] -= family_size
                            assigned = True
                            break
                if assigned:
                    break
            if not assigned:
                print("⚠️ 无法安排更多家庭乘客连座，跳过。")
                break

        # ---- 3. 生成标准乘客（补充剩余）
        remaining_seats = [
            (row, seat)
            for row, seats in seat_map.items()
            for seat in seats
        ]
        random.shuffle(remaining_seats)

        for _ in range(type_counts.get("standard", 0)):
            if not remaining_seats:
                break
            row, seat = remaining_seats.pop()
            passenger = PassengerFactory.create_standard_passenger(passenger_id, row, seat)
            passenger["age"] = random.randint(20, 60)
            passenger["walking_speed"] = round(random.uniform(0.9, 1.5), 2)
            passenger["created_at"] = datetime.now().isoformat()
            passengers.append(passenger)
            passenger_id += 1

        return passengers

    def save_to_csv(self, passengers: List[Dict], filename: str = 'passengers.csv'):
        """
        保存乘客数据到CSV文件
        :param passengers: 乘客数据列表
        :param filename: 输出文件名
        """
        if not passengers:
            raise ValueError("没有乘客数据可保存")

        # 自动收集所有字段
        fieldnames = sorted({k for p in passengers for k in p.keys()})

        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(passengers)

        print(f"✅ 成功保存 {len(passengers)} 名乘客数据到 {filename}")

    def _are_adjacent(self, seat_list: List[str]) -> bool:
        """检查一组座位是否连续"""
        indices = sorted(self.seats_per_row.index(s) for s in seat_list)
        return all(indices[i + 1] - indices[i] == 1 for i in range(len(indices) - 1))

    def visualize_seat_map(self, passengers, rows=30, seats_per_row=['A', 'B', 'C', 'D', 'E', 'F']):
        seat_col_map = {seat: idx for idx, seat in enumerate(seats_per_row)}
        fig, ax = plt.subplots(figsize=(10, rows * 0.3))

        # 设置颜色映射
        color_map = {
            "standard": "#1f77b4",  # 蓝
            "priority": "#2ca02c",  # 绿
            "family": "#ff7f0e"  # 橙
        }

        for p in passengers:
            x = seat_col_map[p['seat']]
            y = rows - p['row']  # 为了让第1排在最上面
            color = color_map.get(p['passenger_type'], "#d3d3d3")
            ax.add_patch(Rectangle((x, y), 1, 1, color=color))
            ax.text(x + 0.5, y + 0.5, str(p['passenger_id']), color='white',
                    ha='center', va='center', fontsize=6)

        # 设置坐标轴
        ax.set_xlim(0, len(seats_per_row))
        ax.set_ylim(0, rows)
        ax.set_xticks(range(len(seats_per_row)))
        ax.set_xticklabels(seats_per_row)
        ax.set_yticks(range(rows))
        ax.set_yticklabels(reversed(range(1, rows + 1)))

        ax.set_title("乘客座位分布图（颜色表示乘客类型）", fontsize=14)
        ax.set_xlabel("座位")
        ax.set_ylabel("排数")
        ax.grid(True, linestyle='--', alpha=0.4)
        # ✅ 保存为 PNG 图像
        plt.tight_layout()
        plt.savefig("seat_map.png", dpi=300)
        print("🖼️ 座位图已保存为 seat_map.png")
        plt.show()


def main():
    # 配置参数
    config = {
        'rows': 30,
        'seats_per_row': ['A', 'B', 'C', 'D', 'E', 'F'],
        'passenger_types': {
            'standard': 0.85,
            'priority': 0.10,
            'family': 0.05
        },
        'output_file': 'passengers.csv'
    }

    # 生成乘客数据
    generator = PassengerGenerator(config['rows'], config['seats_per_row'])
    passengers = generator.generate_passenger_data(config['passenger_types'])

    # 保存到CSV
    generator.save_to_csv(passengers, config['output_file'])
    # 可视化座位分布图
    mpl.rcParams["font.sans-serif"] = ["SimHei"]
    mpl.rcParams["axes.unicode_minus"] = False
    generator.visualize_seat_map(passengers, config['rows'], config['seats_per_row'])


if __name__ == "__main__":
    main()
