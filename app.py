from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel
from error import RequestError

model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:1.5b",
    api_base="http://localhost:11434",
)

agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=model)

# agent.run("Search for the best blues musics of all time")

try:
    result = agent.run("Search for the best blues musics of all time")

except RequestError as err:
    print(f"Request Failed: {err}")

else:
    print(f"Success: {result}")
