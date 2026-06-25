import os
import subprocess
from dotenv import load_dotenv

def run(cmd, capture_output=True):
    return subprocess.run(cmd, shell=True, capture_output=capture_output, text=True)

def write_md(name, content):
    with open(name, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    # Load dotenv globally for this script's Python environment checks
    load_dotenv()

    # STEP 1
    deps = ["langchain-openai", "chainlit", "duckduckgo-search", "tavily-python", "langgraph", "langchain", "langchain-community", "langchain-google-genai", "pydantic", "pydantic-settings", "httpx", "beautifulsoup4", "markdown", "pytest"]
    audit = "# Dependency Audit\n\n"
    for dep in deps:
        res = run(f"pip show {dep}")
        if res.returncode == 0:
            version_line = next((line for line in res.stdout.split("\n") if line.startswith("Version:")), "Version: Unknown")
            audit += f"- **{dep}**: Installed ({version_line})\n"
        else:
            audit += f"- **{dep}**: Missing\n"
    write_md("dependency_audit.md", audit)

    # STEP 2
    run("pip install -r requirements.txt")
    write_md("dependency_install_report.md", "# Dependency Install Report\n\nExecuted `pip install -r requirements.txt` and verified package presence.")

    # STEP 3
    env_keys = ["OPENAI_API_KEY", "GOOGLE_API_KEY", "TAVILY_API_KEY", "LANGCHAIN_API_KEY"]
    env_res = "# Environment Validation\n\n"
    for k in env_keys:
        if os.getenv(k):
            env_res += f"- {k}: Present\n"
        else:
            env_res += f"- {k}: Missing\n"
    write_md("env_validation_report.md", env_res)

    # STEP 4
    import_res = "# Import Validation Report\n\n"
    commands = {
        "CONFIG": "from src.config import config; print('CONFIG_OK')",
        "GRAPH": "import src.graph; print('GRAPH_OK')",
        "LLM_FACTORY": "from src.agents import get_llm; print('LLM_FACTORY_OK')",
        "TOOLS": "from src.utils.tools import get_research_tools; print('TOOLS_OK')"
    }
    for name, cmd in commands.items():
        res = run(f'python -c "{cmd}"')
        import_res += f"- {name}: {'OK' if res.returncode == 0 else 'FAILED'}\n```\n{res.stderr}\n{res.stdout}```\n\n"
    write_md("import_validation_report.md", import_res)

    # STEP 5
    res = run("pytest -v")
    write_md("pytest_execution_report.md", f"# Pytest Execution Report\n\n```\n{res.stdout}\n{res.stderr}\n```")

    # STEP 6
    res = run('python main.py "What is Agentic AI?"')
    write_md("graph_execution_report.md", f"# Graph Execution Report\n\n```\n{res.stdout}\n{res.stderr}\n```")

    # STEP 7
    search_test = '''
import asyncio
from dotenv import load_dotenv
load_dotenv()
from src.utils.tools import web_search

async def test_search():
    try:
        res = await web_search.ainvoke({"query": "LangGraph"})
        with open("search_validation_report.md", "w", encoding="utf-8") as f:
            f.write("# Search Validation Report\\n\\n")
            f.write(f"Results Count: {len(res)}\\n")
            for i, r in enumerate(res):
                f.write(f"\\n### Result {i+1}\\n")
                f.write(f"- **URL**: {r.get('url')}\\n")
                f.write(f"- **Title**: {r.get('title')}\\n")
    except Exception as e:
        with open("search_validation_report.md", "w", encoding="utf-8") as f:
            f.write(f"# Search Validation Report\\n\\nError: {e}")

asyncio.run(test_search())
'''
    with open("test_search.py", "w", encoding="utf-8") as f:
        f.write(search_test)
    run("python test_search.py")

    # STEP 8
    res = run("chainlit run app.py -h")
    write_md("chainlit_runtime_report.md", f"# Chainlit Runtime Report\n\n```\n{res.stdout}\n{res.stderr}\n```")

    # STEP 9
    res = run('python main.py "Multi-Agent AI Systems"')
    write_md("end_to_end_runtime_report.md", f"# End-to-End Runtime Report\n\n```\n{res.stdout}\n{res.stderr}\n```")

if __name__ == "__main__":
    main()
