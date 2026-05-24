"""
examples/01_basic_agent.py - 最简单的 Agent 使用示例

这个文件展示：
1. 如何导入 SimpleAgent
2. 如何用 Agent 回答多个问题
3. 这是后续所有示例的基础
"""

# 第1部分：导入模块
import sys
import os

# 关键：把项目根目录添加到 Python 路径
# 为什么需要这一步？
# 因为直接运行 examples/01_basic_agent.py 时，
# Python 不知道 agent 包在哪里（当前目录是 examples/）
#
# sys.path 是 Python 查找模块的路径列表
# 添加项目根目录后，就可以 from agent.core import SimpleAgent
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 现在可以导入 Agent 了
from agent.core import SimpleAgent


def main():
    """
    主函数：演示 Agent 的基本使用
    """
    print("=" * 60)
    print("Agent 简单测试")
    print("=" * 60)
    print()

    # 创建 Agent 实例
    # 不传参数，会自动使用 .env 中的 DEFAULT_MODEL
    agent = SimpleAgent()

    # 定义一组测试问题
    # 涵盖不同类型：知识问答、数学计算、哲学问题
    questions = [
        "What is the capital of France?",  # 知识型
        "Calculate 15 * 3",  # 计算型
        "What is the meaning of life in one sentence?"  # 开放型
    ]

    # 逐个提问并打印回答
    for i, q in enumerate(questions, 1):
        print(f"Question {i}: {q}")
        print("-" * 40)

        # 调用 Agent 的 act 方法获取回答
        response = agent.act(q)

        print(f"Answer: {response}")
        print()
        print("=" * 60)
        print()


# 第2部分：直接运行时的入口
if __name__ == "__main__":
    main()