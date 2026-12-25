import os
from dotenv import load_dotenv

load_dotenv()

from smolagents import CodeAgent, LiteLLMModel
from tools.builtin import (
    web_searching_tool,
    web_retrieval_tool,
    final_answer_tool,
    python_tool,
    user_input_tool,
)
from tools.custom import summarize_text

MODEL_ID = os.environ["MODEL_ID"]
API_BASE = os.environ["API_BASE"]

model = LiteLLMModel(
    model_id=MODEL_ID,
    api_base=API_BASE,
)

agent = CodeAgent(
    tools=[
        web_searching_tool,
        web_retrieval_tool,
        final_answer_tool,
        python_tool,
        summarize_text,
        user_input_tool,
    ],
    model=model,
)
