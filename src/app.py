import os
from dotenv import load_dotenv

load_dotenv()

from smolagents import CodeAgent, LiteLLMModel
from tools import web_searching_tool, web_retrieval_tool

MODEL_ID = os.environ["MODEL_ID"]

model = LiteLLMModel(
    model_id=MODEL_ID,
    api_base="http://localhost:11434",
)

agent = CodeAgent(tools=[web_searching_tool, web_retrieval_tool], model=model)
