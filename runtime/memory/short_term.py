"""
runtime/memory/short_term.py - 短期记忆（对话上下文）

TODO: 实现滑动窗口记忆
- 保留最近 N 轮对话
- 超过窗口大小的历史自动丢弃
- 可配置窗口大小
"""

# 占位代码，让导入不报错
class ShortTermMemory:
    def __init__(self, window_size=10):
        self.window_size = window_size
        # TODO: 实现记忆存储
        pass

    def add(self, message):
        # TODO: 添加消息到记忆
        pass

    def get(self):
        # TODO: 获取当前记忆
        return []
