from smolagents import (
    DuckDuckGoSearchTool,
    VisitWebpageTool,
    FinalAnswerTool,
    PythonInterpreterTool,
    UserInputTool,
)

web_searching_tool = DuckDuckGoSearchTool()
web_retrieval_tool = VisitWebpageTool()
final_answer_tool = FinalAnswerTool()
python_tool = PythonInterpreterTool(
    authorized_imports=["math", "statistics", "json", "re"],
    timeout_seconds=10,
)
user_input_tool = UserInputTool()

# here's what "web_retrieval_tool" could look like in JavaScript
# const response = await fetch("http://example.com");
# if (!response.ok) {
#   throw new Error(`HTTP ${response.status}`);
# }
# const html = await response.text();
# console.log(html);
