# Import Side-Effect Audit

| File | Import-time actions | External calls | Risk level |
| :--- | :--- | :--- | :--- |
| `src/agents.py` | Class and function declarations | None | Low |
| `src/graph.py` | Instantiates `ResearchPlanner()`, `ResearchSearcher()`, etc. | Triggers `ChatOpenAI` validation which throws Exception without API key | Critical |
| `src/utils/tools.py` | Instantiates `WebSearchTool()` and `ContentExtractor()` | None immediately, but locks in `DuckDuckGoProvider` singleton | Medium |
| `src/utils/web_utils.py` | Sets up `logging` config | None | Low |
| `src/config.py` | Instantiates `ResearchConfig()` | Parses `.env` variables | Low |
