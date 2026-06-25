import os

def find_config_usage(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            for field in [
                "llm_provider", "model_name", "summarization_model", "temperature",
                "openai_api_key", "google_api_key", "search_provider", "tavily_api_key",
                "max_search_results_per_query", "report_format", "citation_style",
                "cache_ttl_days", "history_limit", "langchain_tracing_v2",
                "langchain_api_key", "langchain_project"
            ]:
                if field in content:
                    print(f"Found {field} in {filepath}")
    except Exception as e:
        pass

files = ["src/agents.py", "src/graph.py", "src/utils/web_utils.py", "src/utils/tools.py", "app.py", "main.py"]
for f in files:
    find_config_usage(f)
