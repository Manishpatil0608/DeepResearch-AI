import subprocess

def run(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res

report = "# Phase 6B.2 Implementation Report\n\n## Files Modified\n- src/agents.py\n- src/utils/tools.py\n- src/graph.py\n\n## Verification Output\n\n"

res1 = run('python -c "import src.graph"')
report += "### 1. Import src.graph\n**Expected:** No OpenAI crash\n**Stdout:** " + res1.stdout + "\n**Stderr:** " + res1.stderr + "\n\n"

res2 = run('python -c "from src.graph import create_research_graph; create_research_graph(); print(\'GRAPH_OK\')"')
report += "### 2. create_research_graph()\n**Expected:** GRAPH_OK\n**Stdout:** " + res2.stdout.strip() + "\n**Stderr:** " + res2.stderr + "\n\n"

res3 = run('python -c "from src.config import config; print(config.search_provider)"')
report += "### 3. config.search_provider\n**Expected:** tavily\n**Stdout:** " + res3.stdout.strip() + "\n**Stderr:** " + res3.stderr + "\n\n"

res4 = run('python -c "from src.utils.tools import get_search_tool; tool = get_search_tool(); print(f\'{type(tool).__name__} configured with {type(tool.providers[0]).__name__}\')"')
report += "### 4. get_search_tool() Provider\n**Expected:** WebSearchTool configured with TavilyProvider.\n**Stdout:** " + res4.stdout.strip() + "\n**Stderr:** " + res4.stderr + "\n\n"

with open("phase_6b2_implementation_report.md", "w") as f:
    f.write(report)
print("Verification complete.")
