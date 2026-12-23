# GAIA Benchmark Tool-Calling Agent

A modular Python implementation of an autonomous tool-calling AI agent built using the `smolagents` framework and `LiteLLM`. The agent is designed to solve multi-step reasoning tasks, retrieve information from Wikipedia and web pages, and parse local data files.

## Project Structure

- `main.py`: Entry point responsible for initializing the LLM, configuring the agent, and formatting exact-match outputs.
- `tools.py`: Custom tools for Wikipedia retrieval and multi-format file parsing (`.csv`, `.xlsx`, `.pdf`, `.txt`).
- `requirements.txt`: Project dependencies.

## Setup and Execution

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd gaia-ai-agent
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Set your API key as an environment variable:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```

4. Run the agent:
   ```bash
   python main.py
   ```
