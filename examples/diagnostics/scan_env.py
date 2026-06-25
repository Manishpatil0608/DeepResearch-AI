import os
import ast

def get_env_vars(filepath):
    vars_found = set()
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())
            for node in ast.walk(tree):
                if isinstance(node, ast.Subscript):
                    if isinstance(node.value, ast.Attribute) and node.value.attr == "environ":
                        if isinstance(node.slice, ast.Constant):
                            vars_found.add(node.slice.value)
                elif isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Attribute) and node.func.attr == "getenv":
                        if node.args and isinstance(node.args[0], ast.Constant):
                            vars_found.add(node.args[0].value)
                    if isinstance(node.func, ast.Attribute) and node.func.attr == "get":
                        if isinstance(node.func.value, ast.Attribute) and node.func.value.attr == "environ":
                            if node.args and isinstance(node.args[0], ast.Constant):
                                vars_found.add(node.args[0].value)
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
    return vars_found

files = ["src/config.py", "src/agents.py", "src/graph.py", "src/utils/web_utils.py", "src/utils/tools.py", "app.py", "main.py"]
for f in files:
    print(f, get_env_vars(f))
