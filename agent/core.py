"""
agent/core.py - Agent 核心逻辑

这个文件定义了 Agent 的最基本行为：
接收输入，调用 LLM，返回输出。
"""

# 第1部分：导入依赖
import openai  # OpenAI 的 Python SDK，用于调用 GPT 模型
import os  # 操作系统接口，用于读取环境变量
from dotenv import load_dotenv  # 从 .env 文件加载环境变量

# 第2部分：加载环境变量
# load_dotenv() 会找项目根目录的 .env 文件
# 把文件里的 OPENAI_API_KEY=sk-xxx 加载成环境变量
# 这样 os.getenv("OPENAI_API_KEY") 就能读取到
load_dotenv()


# 第3部分：定义 Agent 类
class SimpleAgent:
    """
    最简单的 Agent 实现

    功能：
    - 接收用户输入
    - 调用 OpenAI API
    - 返回 LLM 的回复

    局限性（后续会改进）：
    - 没有记忆（每次对话都是独立的）
    - 不能调用工具/函数
    - 不能执行代码
    """

    def __init__(self, model=None, provider=None):
        """
        provider: 'openai' 或 'deepseek'
        """
        self.model = model or os.getenv("DEFAULT_MODEL", "deepseek-chat")
        provider = provider or os.getenv("PROVIDER", "deepseek")

        # 根据 provider 选择不同的配置
        if provider == "deepseek":
            api_key = os.getenv("DEEPSEEK_API_KEY")
            base_url = "https://api.deepseek.com/v1"
        elif provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            base_url = "https://api.openai.com/v1"
        else:
            raise ValueError(f"Unknown provider: {provider}")

        self.client = openai.OpenAI(
            api_key=api_key,
            base_url=base_url
        )

    def act(self, user_input: str, history: list = None) -> str:
        """
        Agent 的"行动"方法 - 这是整个 Agent 的核心

        参数：
            user_input: 用户的输入（字符串）
            history: 历史对话记录（可选），格式为 OpenAI 的消息列表

        返回：
            LLM 的回复内容（字符串）

        工作流程：
            1. 构建消息列表（system prompt + 历史 + 当前输入）
            2. 调用 OpenAI API
            3. 提取并返回回复内容
        """

        # 第1步：构建消息列表
        # system prompt：设定 AI 的角色和行为
        messages = [
            {"role": "system", "content": "You are a helpful assistant."}
        ]

        # 如果有历史记录，加入消息列表
        # 这样 Agent 就能"记住"之前说过的话
        if history:
            messages.extend(history)  # extend 把列表中的元素逐个加入

        # 加入当前用户输入
        messages.append({"role": "user", "content": user_input})

        # 第2步：调用 OpenAI API
        # chat.completions.create 是 OpenAI 的聊天补全接口
        response = self.client.chat.completions.create(
            model=self.model,  # 使用的模型
            messages=messages  # 消息列表
        )

        # 第3步：提取回复内容
        # response.choices[0] 取第一个回复（一般只有一个）
        # .message.content 取消息的文本内容
        return response.choices[0].message.content


# 第4部分：直接运行此文件时的测试代码
# if __name__ == "__main__" 的作用：
# - 直接运行 python agent/core.py 时，执行这里
# - 被 import 时（from agent.core import SimpleAgent），不执行这里
if __name__ == "__main__":
    # 创建 Agent 实例
    agent = SimpleAgent()

    # 测试一下
    response = agent.act("What is 2+2?")
    print(f"Agent response: {response}")