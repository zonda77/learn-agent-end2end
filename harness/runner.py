"""
harness/runner.py - Harness 运行器

TODO: 实现 Agent 评估运行器
- 串行/并行执行任务
- 结果收集
- 报告生成
- 缓存支持
"""

class HarnessRunner:
    def __init__(self, agent, env, evaluator):
        self.agent = agent
        self.env = env
        self.evaluator = evaluator

    def run_single(self, task):
        """运行单个任务"""
        pass

    def run_benchmark(self, tasks):
        """运行一组任务"""
        pass
