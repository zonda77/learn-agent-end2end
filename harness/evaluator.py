"""
harness/evaluator.py - 评估器

TODO: 实现 Agent 性能评估
- 任务成功率
- 平均步骤数
- Token 使用量
- 成本计算
"""

class Evaluator:
    def __init__(self):
        self.results = []

    def evaluate(self, task, agent_output, expected_output):
        """评估单个任务"""
        # TODO: 实现评估逻辑
        pass

    def summary(self):
        """生成评估报告"""
        return {}
