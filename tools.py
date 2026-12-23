import pandas as pd
import wikipedia
from pypdf import PdfReader
from smolagents import tool

wikipedia.set_user_agent("GAIA-Agent-Project/1.0")


def _extract_pdf_text(file_path: str) -> str:
    reader = PdfReader(file_path)
    pages_text = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages_text)[:15000]


def _extract_plain_text(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        return file.read()[:15000]


@tool
def search_wikipedia(query: str) -> str:
    """Searches Wikipedia for a given topic and returns the main page content.

    Args:
        query: The topic or article title to search for.
    """
    try:
        search_results = wikipedia.search(query)
        if not search_results:
            return "No results found on Wikipedia."

        page = wikipedia.page(search_results[0], auto_suggest=False)
        return f"Title: {page.title}\n\n{page.content[:15000]}"
    except Exception as error:
        return f"Wikipedia search failed: {error}"


@tool
def read_local_file(file_path: str) -> str:
    """Reads text or tabular data from a local file (CSV, Excel, PDF, or TXT).

    Args:
        file_path: The local path of the file to read.
    """
    try:
        if file_path.endswith(".csv"):
            return pd.read_csv(file_path).to_string()

        if file_path.endswith((".xlsx", ".xls")):
            return pd.read_excel(file_path).to_string()

        if file_path.endswith(".pdf"):
            return _extract_pdf_text(file_path)

        return _extract_plain_text(file_path)
    except Exception as error:
        return f"Failed to read file: {error}"
