from smolagents import CodeAgent, LiteLLMModel
from tools import web_searching_tool, web_retrieval_tool

model = LiteLLMModel(
    model_id="ollama_chat/qwen2:7b",
    api_base="http://localhost:11434",
)

agent = CodeAgent(tools=[web_searching_tool, web_retrieval_tool], model=model)
