import simpy
import random
import numpy as np
import matplotlib.pyplot as plt
from pylab import mpl
from collections import defaultdict

from src.algorithms.boarding_strategy_factory import BoardingStrategyFactory
from src.passengers.passenger_loader import PassengerLoader


class Airplane:
    def __init__(self, env, rows, seats_per_row):
        self.env = env
        self.rows = rows
        self.seats_per_row = seats_per_row
        self.seats = {
            (row, seat): None
            for row in range(1, rows + 1)
            for seat in seats_per_row
        }


class BoardingSimulator:
    def __init__(self, env, airplane, passengers, boarding_strategy):
        self.env = env
        self.airplane = airplane
        self.passengers = passengers
        self.strategy = BoardingStrategyFactory.get_strategy(boarding_strategy)
        self.boarding_gate = simpy.Resource(env, capacity=1)
        self.aisle = simpy.Resource(env, capacity=1)
        self.rows = airplane.rows
        self.seats_per_row = airplane.seats_per_row
        self.interference_count = 0
        self._organize_passengers()

    def _organize_passengers(self):
        self.passengers = self.strategy.organize_passengers(
            self.passengers, self.rows, self.seats_per_row
        )

    def board_passengers(self):
        priority_passengers = [p for p in self.passengers if p.has_priority]
        regular_passengers = [p for p in self.passengers if not p.has_priority]

        for p in priority_passengers:
            self.env.process(self.board_passenger(p))
            yield self.env.timeout(random.uniform(0.3, 1))

        for p in regular_passengers:
            self.env.process(self.board_passenger(p))
            yield self.env.timeout(random.uniform(0.5, 2))

    def board_passenger(self, passenger):
        passenger.boarding_time = self.env.now

        with self.boarding_gate.request() as request:
            yield request
            boarding_time = self._calculate_boarding_time(passenger)
            yield self.env.timeout(boarding_time)

        with self.aisle.request() as request:
            yield request
            walk_time = passenger.row * 1.0 + random.uniform(-0.5, 0.5)
            yield self.env.timeout(walk_time)

        seat_time = self._calculate_seating_time(passenger)
        yield self.env.timeout(seat_time)

        passenger.seated_time = self.env.now
        self.airplane.seats[(passenger.row, passenger.seat)] = passenger

    def _calculate_boarding_time(self, p):
        base_time = random.uniform(5, 10)
        luggage_time = p.luggage_count * random.uniform(3, 7)
        return base_time + luggage_time

    def _calculate_seating_time(self, p):
        seat_index = self.seats_per_row.index(p.seat)
        interference_time = 0
        for i in range(seat_index):
            neighbor_seat = self.seats_per_row[i]
            if self.airplane.seats[(p.row, neighbor_seat)] is not None:
                interference_time += random.uniform(5, 10)
                self.interference_count += 1
        return interference_time + random.uniform(2, 5)


def run_simulation_once(strategy: str, passenger_csv: str, rows=30, seats_per_row=None):
    if seats_per_row is None:
        seats_per_row = ['A', 'B', 'C', 'D', 'E', 'F']

    env = simpy.Environment()
    passengers = PassengerLoader.load_from_csv(passenger_csv)

    airplane = Airplane(env, rows, seats_per_row)
    simulator = BoardingSimulator(env, airplane, passengers, strategy)

    env.process(simulator.board_passengers())
    env.run()

    boarding_times = [p.seated_time - p.boarding_time for p in passengers]
    total_time = max(p.seated_time for p in passengers)

    # 满意度指标：
    family_groups = defaultdict(list)
    priority_times = []
    for p in passengers:
        if p.passenger_type == "priority":
            priority_times.append(p.seated_time - p.boarding_time)
        if getattr(p, "family_id", None):
            family_groups[p.family_id].append(p)

    family_time_diffs = []
    for fam in family_groups.values():
        if len(fam) < 2:
            continue
        times = [p.seated_time for p in fam]
        family_time_diffs.append(max(times) - min(times))

    return {
        'total_time': total_time,
        'mean_time': np.mean(boarding_times),
        'max_time': max(boarding_times),
        'min_time': min(boarding_times),
        'std_dev': np.std(boarding_times),
        'boarding_times': boarding_times,
        'interference_count': simulator.interference_count,
        'priority_avg_time': np.mean(priority_times) if priority_times else 0.0,
        'family_sync_score': np.mean(family_time_diffs) if family_time_diffs else 0.0
    }


def run_multiple_simulations(strategy, passenger_csv, rounds=5):
    metrics = defaultdict(list)

    for _ in range(rounds):
        result = run_simulation_once(strategy, passenger_csv)
        for k in ['total_time', 'mean_time', 'max_time', 'min_time', 'std_dev']:
            metrics[k].append(result[k])
        for k in ['boarding_times', 'interference_count', 'priority_avg_time', 'family_sync_score']:
            metrics[k].append(result[k])

    return {
        'strategy': strategy,
        'total_time': np.mean(metrics['total_time']),
        'mean_time': np.mean(metrics['mean_time']),
        'max_time': np.mean(metrics['max_time']),
        'min_time': np.mean(metrics['min_time']),
        'std_dev': np.mean(metrics['std_dev']),
        'boarding_times': metrics['boarding_times'][0],  # 只画第一轮分布
        'interference_count': np.mean(metrics['interference_count']),
        'priority_avg_time': np.mean(metrics['priority_avg_time']),
        'family_sync_score': np.mean(metrics['family_sync_score']),
        'satisfaction_score': (
                np.mean(metrics['interference_count']) +
                np.mean(metrics['priority_avg_time']) +
                np.mean(metrics['family_sync_score'])
        )
    }


def main():
    print("📊 启动登机策略对比模拟...\n")

    # 策略列表（确保这些策略在 BoardingStrategyFactory 中已注册）
    strategies = BoardingStrategyFactory.list_strategies()

    passenger_csv = 'src/passengers/passengers.csv'
    rounds = 100  # 每个策略运行轮数
    results = []

    for strategy in strategies:
        print(f"▶ 运行策略 {strategy} 中...")
        result = run_multiple_simulations(strategy, passenger_csv, rounds)
        results.append(result)

    # 登机效率输出
    print("\n📋 登机效率对比结果（平均值）：")
    print("{:<30} {:>10} {:>12} {:>10} {:>10} {:>10}".format(
        "策略", "总时间", "平均时间", "最短", "最长", "标准差"
    ))
    for res in results:
        print("{:<30} {:>10.2f} {:>12.2f} {:>10.2f} {:>10.2f} {:>10.2f}".format(
            res['strategy'], res['total_time'], res['mean_time'],
            res['min_time'], res['max_time'], res['std_dev']
        ))

    # 满意度指标输出
    print("\n💡 附加乘客满意度指标（越低越好）:")
    print("{:<30} {:>12} {:>18} {:>16} {:>16}".format("策略", "座位干扰次数", "家庭协同耗时差", "优先乘客平均耗时", "满意度综合得分"))
    for res in results:
        print("{:<30} {:>12.1f} {:>18.2f} {:>16.2f} {:>16.2f}".format(
            res['strategy'],
            res['interference_count'],
            res['family_sync_score'],
            res['priority_avg_time'],
            res['satisfaction_score']
        ))

    # 最佳策略
    best = min(results, key=lambda x: x['total_time'])
    worst = max(results, key=lambda x: x['total_time'])
    improvement = (worst['total_time'] - best['total_time']) / worst['total_time'] * 100
    print(f"\n✅ 最快策略为【{best['strategy']}】，比最慢快了 {improvement:.2f}%")

    # 可视化图表
    mpl.rcParams["font.sans-serif"] = ["SimHei"]
    mpl.rcParams["axes.unicode_minus"] = False
    print("\n📈 绘制登机时间分布图...")
    plt.figure(figsize=(10, 6))
    for res in results:
        plt.hist(res['boarding_times'], bins=25, alpha=0.5, label=res['strategy'])

    plt.title("各策略乘客登机耗时分布")
    plt.xlabel("登机耗时（秒）")
    plt.ylabel("乘客人数")
    plt.legend()
    plt.tight_layout()
    plt.savefig("boarding_time_distribution.png", dpi=300)  # 保存为 PNG 文件，300 dpi 分辨率
    plt.show()




if __name__ == "__main__":
    main()
