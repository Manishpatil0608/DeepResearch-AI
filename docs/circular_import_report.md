# Circular Import Report

Dependency mapping trace:
- `app.py` -> `src.graph`, `src.callbacks`
- `src.graph` -> `src.agents`, `src.state`
- `src.agents` -> `src.utils.tools`, `src.config`
- `src.utils.tools` -> `src.utils.web_utils`

**Cycles Detected:** None currently executing.
**Classification:** Low Risk.
However, if `src/utils/tools.py` attempts to import `src/agents.py` (e.g. to use `get_llm()` for extraction) while `src/agents.py` imports `src/utils/tools.py`, a Critical circular dependency will form.
