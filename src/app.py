from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel
from src.error import RequestError

model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:1.5b",
    api_base="http://localhost:11434",
)

agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=model)
