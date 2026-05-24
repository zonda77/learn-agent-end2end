# Agent Playground – 端到端学习 Agent 搭建与 Harness 优化

## 学习路线
1. 手写 ReAct Agent 循环
2. 逐步增加 Memory / Sandbox / Gateway
3. 构建 Harness 并优化并行评估

## 快速开始
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp config/example.env .env
# 编辑 .env 填入你的 OPENAI_API_KEY
