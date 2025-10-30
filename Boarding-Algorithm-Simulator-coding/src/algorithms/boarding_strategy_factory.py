from src.algorithms.back_to_front_strategy import BackToFrontStrategy
from src.algorithms.boarding_strategy import BoardingStrategy
from src.algorithms.front_to_back_strategy import FrontToBackStrategy
from src.algorithms.improved_zoned_two_stage_strategy import ImprovedZonedTwoStageStrategy
from src.algorithms.random_strategy import RandomStrategy
from src.algorithms.window_middle_aisle_strategy import WindowMiddleAisleStrategy
from src.algorithms.zoned_two_stage_strategy import ZonedTwoStageStrategy


class BoardingStrategyFactory:
    """登机策略工厂"""

    _strategies = {
        'front-to-back': FrontToBackStrategy(),
        'back-to-front': BackToFrontStrategy(),
        'random': RandomStrategy(),
        'window-middle-aisle': WindowMiddleAisleStrategy(),
        'zoned_two_stage': ZonedTwoStageStrategy(),
        'improved_zoned_two_stage': ImprovedZonedTwoStageStrategy(),
    }

    @classmethod
    def get_strategy(cls, strategy_name):
        """获取指定策略"""
        strategy = cls._strategies.get(strategy_name)
        if not strategy:
            raise ValueError(f"未知的登机策略: {strategy_name}")
        return strategy

    @classmethod
    def add_strategy(cls, name, strategy):
        """添加新策略"""
        if not isinstance(strategy, BoardingStrategy):
            raise TypeError("策略必须是BoardingStrategy的实例")
        cls._strategies[name] = strategy

    @classmethod
    def list_strategies(cls):
        """列出所有可用策略"""
        return list(cls._strategies.keys())