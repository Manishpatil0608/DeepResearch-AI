# Search Provider Routing Validation

Currently, `get_search_tool()` does **NOT** exist in the codebase.
In `src/utils/tools.py`, the following is executed at module level:
`_search_tool = WebSearchTool()`

Inside `WebSearchTool.__init__`:
`self.providers = providers or [DuckDuckGoProvider(max_results)]`

**Record:**
- Provider selected: `DuckDuckGoProvider` (Hardcoded default)
- Provider configuration: Config `SEARCH_PROVIDER=tavily` is completely ignored.
- Max results configuration: Defaults to 5. Ignores `config.max_search_results_per_query`.
