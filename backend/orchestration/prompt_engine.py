
class PromptEngine:
    @staticmethod
    def initial_state_prompt(age: int, city: str, personality: str, risk_preference: int, decision: str):
        return f"""
        请根据以下用户信息生成初始状态模型，仅返回JSON：
        年龄: {age}
        城市: {city}
        性格: {personality}
        风险偏好: {risk_preference} (0-100)
        决策内容: {decision}

        输出JSON格式必须包含以下字段：
        {{
            "career": {{ "income": number, "position": "string", "growthRate": number }},
            "finance": {{ "cash": number, "debt": number }},
            "mental": {{ "stress": number, "happiness": number }},
            "relationships": {{ "familySupport": number, "socialCircle": number }},
            "riskLevel": number
        }}
        """

    @staticmethod
    def timeline_propagation_prompt(previous_state: dict, time_delta: str, personality: str):
        return f"""
        基于上一个时间节点的状态，推进到{time_delta}后的状态。保持逻辑连续性和因果一致性。
        仅返回JSON。

        上一个状态: {previous_state}
        用户性格: {personality}

        输出JSON格式同上。
        """

    @staticmethod
    def worst_case_prompt(previous_state: dict, time_delta: str):
        return f"""
        基于当前状态，引入负面变量（经济下行、合伙人问题、心理压力、行业衰退等），生成最坏可能的发展路径到{time_delta}后。
        仅返回JSON。

        当前状态: {previous_state}

        输出JSON格式同上。
        """

    @staticmethod
    def best_case_prompt(previous_state: dict, time_delta: str):
        return f"""
        基于当前状态，引入正向变量（贵人资源、行业风口、心理成长、资本助力等），生成最佳可能的发展路径到{time_delta}后。
        仅返回JSON。

        当前状态: {previous_state}

        输出JSON格式同上。
        """

    @staticmethod
    def narrative_prompt(state: dict, time_point: str):
        return f"""
        为以下状态在{time_point}时间节点生成一段叙述性文本（约100-200字）。

        状态数据: {state}
        """

    @staticmethod
    def summary_prompt(timeline_states: list):
        return f"""
        基于以下时间线状态，生成一句具有传播性的总结语（20-30字）。

        时间线状态: {timeline_states}
        """

    @staticmethod
    def probability_prompt(timeline_states: list):
        return f"""
        基于以下时间线状态，计算成功概率和崩坏概率（0-100），仅返回JSON：
        {{ "success_probability": number, "collapse_probability": number }}

        时间线状态: {timeline_states}
        """
