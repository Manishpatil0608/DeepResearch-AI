import os

terms = ["return []", "return {}", "pass", "TODO", "FIXME", "Simplified", "Placeholder", "Mock", "example.com"]
files_to_check = [
    "src/agents.py", "src/graph.py", "src/utils/tools.py", "src/utils/web_utils.py"
]

with open("placeholder_audit.md", "w") as f:
    f.write("# Placeholder Audit\n\n")
    for filepath in files_to_check:
        full_path = os.path.join(os.getcwd(), filepath)
        if not os.path.exists(full_path): continue
        with open(full_path, "r", encoding="utf-8") as rf:
            lines = rf.readlines()
        for i, line in enumerate(lines):
            for t in terms:
                if t in line:
                    f.write(f"**File:** {filepath}\n")
                    f.write(f"**Line:** {i+1}\n")
                    f.write(f"**Exact code:** `{line.strip()}`\n")
                    f.write(f"**Severity:** HIGH (Placeholder/Mock logic)\n\n")
