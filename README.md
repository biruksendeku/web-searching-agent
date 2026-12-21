# Web Searching Agent

A small Python example that uses [`smolagents`](https://github.com/huggingface/smolagents) with a local Ollama model and the DuckDuckGo search tool.

When run, the agent searches for the best blues music of all time and prints the result.

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) running locally
- The `qwen2.5:1.5b` Ollama model

## Installation

1. Clone the repository and enter the project directory:

   ```powershell
   git clone https://github.com/biruksendeku/web-searching-agent.git
   cd web-searching-agent
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the required Python package:

   ```powershell
   pip install smolagents
   ```

4. Start Ollama and download the model:

   ```powershell
   ollama pull qwen2.5:1.5b
   ```

Ollama should be available at `http://localhost:11434`.

## Usage

Run the agent from the project directory:

```powershell
python app.py
```

The output is printed to the terminal.

## How It Works

- `app.py` creates a `LiteLLMModel` configured for the local Ollama model.
- `DuckDuckGoSearchTool` gives the `CodeAgent` web search capability.
- The agent runs the query: "Search for the best blues musics of all time".
- `error.py` defines `RequestError`, a custom exception used by the example.

## Troubleshooting

- If the model cannot be reached, confirm that Ollama is running and that `qwen2.5:1.5b` is installed.
- If a package import fails, ensure the virtual environment is activated and run `pip install smolagents` again.
- If DuckDuckGo search fails, check your internet connection or try again when the search service is available.
