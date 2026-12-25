# Web Searching Agent

A Python example that uses [`smolagents`](https://github.com/huggingface/smolagents) to run an agent with a local Ollama chat model. The agent can search the web with DuckDuckGo, retrieve webpage content, run a restricted Python interpreter, return a final answer, and summarize text.

When run, the example searches for the best blues music by John O'Leary and prints the result.

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) running locally
- The configured Ollama chat model (for example, `qwen2:7b`)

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
   pip install smolagents python-dotenv requests
   ```

4. Start Ollama and download the model configured in `.env.example`:

   ```powershell
   ollama pull qwen2:7b
   ```

5. Create a local environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

The default `.env.example` settings are:

```dotenv
MODEL_ID="ollama_chat/qwen2:7b"
API_BASE="http://localhost:11434"
```

## Usage

Run the agent from the project directory:

```powershell
python run_agent.py
```

The agent runs the search query `"Search for the best John O'Leary's blues musics of all time"` and prints the result.

## How It Works

- `src/app.py` loads `MODEL_ID` and `API_BASE` from `.env`, creates a `LiteLLMModel`, and configures the `CodeAgent`.
- `src/tools/builtin.py` provides DuckDuckGo search, webpage retrieval, final-answer, and restricted Python interpreter tools.
- `src/tools/custom.py` provides a `summarize_text` tool that returns a summarization prompt. It is a placeholder and does not call an LLM directly.
- `run_agent.py` starts the agent, handles request and unexpected errors, and prints the final result.

## Troubleshooting

- If the model cannot be reached, confirm that Ollama is running and that the model from `MODEL_ID` is installed.
- If the `.env` values are missing or invalid, copy `.env.example` to `.env` and update it as needed.
- If a package import fails, ensure the virtual environment is activated and reinstall the dependencies.
- If DuckDuckGo search fails, check your internet connection or try again when the search service is available.

## License

This project is licensed under the [MIT License](LICENSE).
