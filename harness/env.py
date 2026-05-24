"""
harness/env.py - 环境抽象接口

TODO: 定义 Agent 交互环境的抽象接口
- step(action) -> observation, reward, done
- reset() -> initial_observation
- 类似 OpenAI Gym 接口
"""

class Env:
    def __init__(self):
        pass

    def reset(self, task=None):
        """重置环境，返回初始观察"""
        pass

    def step(self, action):
        """执行动作，返回 (observation, reward, done)"""
        pass
