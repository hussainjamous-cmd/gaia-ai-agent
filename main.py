import os
import re
from smolagents import LiteLLMModel, ToolCallingAgent, VisitWebpageTool
from tools import read_local_file, search_wikipedia

MODEL_NAME = "gemini/gemini-3.5-flash-lite"
MAX_AGENT_STEPS = 8


def format_final_answer(raw_output: str) -> str:
    cleaned = re.sub(
        r"^(FINAL ANSWER|Final Answer|Answer)\s*:\s*",
        "",
        raw_output.strip(),
        flags=re.IGNORECASE,
    )
    return cleaned.strip().rstrip(".")


def initialize_agent(api_key: str) -> ToolCallingAgent:
    llm_model = LiteLLMModel(model_id=MODEL_NAME, api_key=api_key)
    agent_tools = [search_wikipedia, read_local_file, VisitWebpageTool()]

    return ToolCallingAgent(
        tools=agent_tools,
        model=llm_model,
        max_steps=MAX_AGENT_STEPS,
        verbosity_level=0,
    )


def run_task(agent: ToolCallingAgent, question: str, file_path: str = None) -> str:
    file_hint = ""
    if file_path:
        file_hint = f"\nAttached file path: '{file_path}'. Use read_local_file to inspect it."

    prompt = (
        f"Question: {question}{file_hint}\n"
        "Return ONLY the exact final answer (number, word, or short comma-separated list). "
        "Do not include explanations or trailing punctuation."
    )

    raw_response = str(agent.run(prompt))
    return format_final_answer(raw_response)


def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable is not set.")
        return

    agent = initialize_agent(api_key)
    sample_question = "How many studio albums were published by Mercedes Sosa between 2000 and 2009 (included)?"

    answer = run_task(agent, sample_question)
    print(f"Question: {sample_question}")
    print(f"Answer: {answer}")


if __name__ == "__main__":
    main()
