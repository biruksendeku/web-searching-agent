from smolagents import DuckDuckGoSearchTool, VisitWebpageTool

web_searching_tool = DuckDuckGoSearchTool()
web_retrieval_tool = VisitWebpageTool()

# here's what "web_retrieval_tool" could look like in JavaScript
# const response = await fetch("http://example.com");
# if (!response.ok) {
#   throw new Error(`HTTP ${response.status}`);
# }
# const html = await response.text();
# console.log(html);
