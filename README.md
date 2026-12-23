# GAIA Benchmark Tool-Calling Agent

Modular Python agent built with `smolagents` and `LiteLLM` for multi-step reasoning, web retrieval, and local file parsing.

## Structure
- `main.py`: Agent setup and exact-match formatting.
- `tools.py`: Wikipedia search and multi-format file readers.
- `requirements.txt`: Required libraries.

## Usage
1. Clone:
   ```bash
   git clone https://github.com
   cd gaia-ai-agent
   ```
2. Install & Run:
   ```bash
   pip install -r requirements.txt
   export GEMINI_API_KEY="your_api_key_here"
   python main.py
   ```
