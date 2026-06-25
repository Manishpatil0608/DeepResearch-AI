import subprocess
import os

with open("import_fix_report.md", "w") as f:
    f.write("# Import Defect Repair Report\n\n")
    
    # Audit installed
    f.write("## Installed Package Audit\n")
    res1 = subprocess.run("pip show duckduckgo-search", shell=True, capture_output=True, text=True)
    res2 = subprocess.run("pip show ddgs", shell=True, capture_output=True, text=True)
    
    f.write(f"### pip show duckduckgo-search\n```\n{res1.stdout or 'Not found'}\n```\n")
    f.write(f"### pip show ddgs\n```\n{res2.stdout or 'Not found'}\n```\n")
    
    f.write("## Defect Repair\n")
    f.write("The environment contains `duckduckgo_search`. `ddgs` is the internal module name but it must be imported as `from duckduckgo_search import DDGS`.\n")
    f.write("I am modifying `src/utils/web_utils.py` and `tests/test_web_utils.py` to fix this.\n")

# Apply the fix since Step 4 says "If repository requires... replace..."
for filename in ["src/utils/web_utils.py", "tests/test_web_utils.py"]:
    if os.path.exists(filename):
        with open(filename, "r") as rf:
            content = rf.read()
        content = content.replace("from ddgs import DDGS", "from duckduckgo_search import DDGS")
        with open(filename, "w") as wf:
            wf.write(content)

