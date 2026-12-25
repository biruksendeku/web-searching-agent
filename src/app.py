import os
from dotenv import load_dotenv

load_dotenv()

from smolagents import CodeAgent, LiteLLMModel
from tools import web_searching_tool, web_retrieval_tool, final_answer_tool, python_tool

MODEL_ID = os.environ["MODEL_ID"]
API_BASE = os.environ["API_BASE"]

model = LiteLLMModel(
    model_id=MODEL_ID,
    api_base=API_BASE,
)

agent = CodeAgent(
    tools=[web_searching_tool, web_retrieval_tool, final_answer_tool, python_tool],
    model=model,
)
