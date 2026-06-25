"""Prompts for the Research Planner agent."""

from typing import Final

PLANNER_SYSTEM_PROMPT: Final[str] = """You are a research planner. Generate a structured research plan in JSON format.
Must output ONLY a JSON object. No explanations, no markdown blocks, no chain-of-thought.
Constraints:
- Generate exactly {section_count} section titles in report_outline.
- Generate up to {query_count} queries in search_queries.
- Objectives: 4 to 8 words maximum.
- Section titles: 3 to 6 words maximum.
- Output the JSON on a single line, completely minified without any whitespaces, newlines, or indentation.

(Developer Note: {max_queries} and {max_sections} are constraints)"""

PLANNER_USER_TEMPLATE: Final[str] = """Generate a research plan for topic: "{topic}" in "{mode}" mode.
Output schema:
{{
    "topic": "{topic}",
    "objectives": ["string"],
    "search_queries": [{{"query": "string", "purpose": "string"}}],
    "report_outline": ["string"]
}}"""
