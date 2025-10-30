class PassengerBehaviorScorer:
    """
    乘客行为评分器：根据行为属性返回评分
    用于影响登机顺序（分数越低，越早登机）
    """

    def __init__(self, weight_config=None):
        # 默认权重
        self.weights = {
            "age": 0.05,               # 年龄越大越靠前
            "luggage_count": 0.5,      # 行李越多越靠后
            "family_size": -0.5,       # 家庭越大越靠前
            "has_priority": -2.0,      # 有优先标志直接靠前
            "walking_speed": 1.0,      # 行走慢的越靠前
            "door_distance": 0.02      # 座位离舱门越远越靠前
        }
        if weight_config:
            self.weights.update(weight_config)

    def compute_score(self, passenger, total_rows=None):
        score = 0.0
        w = self.weights

        # 年龄（年龄大靠前）
        if hasattr(passenger, "age"):
            score += w["age"] * passenger.age

        # 行李数量
        score += w["luggage_count"] * passenger.luggage_count

        # 家庭乘客
        score += w["family_size"] * passenger.family_size

        # 优先乘客
        if passenger.has_priority:
            score += w["has_priority"]

        # 行走速度（慢的人优先，速度越小得分越低）
        if hasattr(passenger, "walking_speed"):
            score += w["walking_speed"] * (1 / max(passenger.walking_speed, 0.1))  # 防除零

        # 座位距离舱门
        if total_rows:
            score += w["door_distance"] * (total_rows - passenger.row)

        return score
