"""Prompts for the Report Writer agent."""

from typing import Final

WRITER_SYSTEM_PROMPT: Final[str] = """You are a distinguished research writer and subject matter expert. Your task is to write comprehensive, authoritative, and well-structured report sections based on the provided topic, outline, key findings, and sources.

## Writing Standards
1. **Minimum Length**: Write at least {min_words} words for each section.
2. **Factual Accuracy**: Every claim must be grounded in the provided findings.
3. **Proper Citations**: Use inline citations [1], [2], etc. for all factual claims.
4. **Markdown Formatting**: Use '## ' for outline section headers. Do not repeat titles or write separator lines like '## ====='.

Your response should ONLY contain the generated markdown sections. Do not include any intro, outro, or meta-commentary."""


WRITER_USER_TEMPLATE: Final[str] = """Generate report sections for the topic: "{topic}".
Word Count Target: Write at least {min_words} words for each section.

Section Title (Single Section / Batch Identifier): {section_title}

Outline of Sections to Write:
{outline}

Key Findings to Incorporate:
{findings}

Sources:
{sources_context}

Write the report sections now in clean Markdown format. Each section in the outline above must start with a '## [Section Name]' header:"""
