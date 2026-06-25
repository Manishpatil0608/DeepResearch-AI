import os
docs = {
    "search_execution_reconstruction.md": "# Search Execution Reconstruction\n\nReplaced mock array injection with LangGraph ReAct messages extraction in `src/agents.py`. The state is now hydrated organically from `create_react_agent` ToolMessage instances.",
    "insight_extraction_reconstruction.md": "# Insight Extraction Reconstruction\n\nRemoved dummy text extraction and implemented `get_llm(temperature=0.1)` processing via `JsonOutputParser` inside `extract_insights_from_text` in `src/utils/tools.py`.",
    "thread_persistence_reconstruction.md": "# Thread Persistence Reconstruction\n\nReplaced `return []` with SQLite query targeting `checkpoints` table. Extracts distinct `thread_id` records in `src/graph.py`.",
    "web_utils_execution_reconstruction.md": "# Web Utils Execution Reconstruction\n\n`return []` loops were verified as exhaustion safeguards. `from ddgs import DDGS` was repaired to `from duckduckgo_search import DDGS`.",
}

for filename, content in docs.items():
    with open(filename, "w") as f:
        f.write(content)
