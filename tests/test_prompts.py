import pytest
from src.prompts import (
    PLANNER_SYSTEM_PROMPT, PLANNER_USER_TEMPLATE,
    SEARCHER_SYSTEM_PROMPT, SEARCHER_USER_TEMPLATE,
    SYNTHESIZER_SYSTEM_PROMPT, SYNTHESIZER_USER_TEMPLATE,
    WRITER_SYSTEM_PROMPT, WRITER_USER_TEMPLATE,
)

def test_planner_prompts():
    """Test planner prompts structure and formatting keys."""
    assert isinstance(PLANNER_SYSTEM_PROMPT, str)
    assert len(PLANNER_SYSTEM_PROMPT) > 100
    assert "{max_queries}" in PLANNER_SYSTEM_PROMPT
    assert "{max_sections}" in PLANNER_SYSTEM_PROMPT
    
    assert isinstance(PLANNER_USER_TEMPLATE, str)
    assert len(PLANNER_USER_TEMPLATE) > 100
    assert "{topic}" in PLANNER_USER_TEMPLATE

def test_searcher_prompts():
    """Test searcher prompts structure and formatting keys."""
    assert isinstance(SEARCHER_SYSTEM_PROMPT, str)
    assert len(SEARCHER_SYSTEM_PROMPT) > 100
    assert "{max_searches}" in SEARCHER_SYSTEM_PROMPT
    assert "{max_results_per_search}" in SEARCHER_SYSTEM_PROMPT
    assert "{expected_total_results}" in SEARCHER_SYSTEM_PROMPT
    
    assert isinstance(SEARCHER_USER_TEMPLATE, str)
    assert len(SEARCHER_USER_TEMPLATE) > 100
    assert "{topic}" in SEARCHER_USER_TEMPLATE
    assert "{objectives}" in SEARCHER_USER_TEMPLATE
    assert "{queries}" in SEARCHER_USER_TEMPLATE
    assert "{min_sources}" in SEARCHER_USER_TEMPLATE

def test_synthesizer_prompts():
    """Test synthesizer prompts structure and formatting keys."""
    assert isinstance(SYNTHESIZER_SYSTEM_PROMPT, str)
    assert len(SYNTHESIZER_SYSTEM_PROMPT) > 100
    # No dynamic formatting in system prompt currently
    
    assert isinstance(SYNTHESIZER_USER_TEMPLATE, str)
    assert len(SYNTHESIZER_USER_TEMPLATE) > 100
    assert "{topic}" in SYNTHESIZER_USER_TEMPLATE
    assert "{results}" in SYNTHESIZER_USER_TEMPLATE

def test_writer_prompts():
    """Test writer prompts structure and formatting keys."""
    assert isinstance(WRITER_SYSTEM_PROMPT, str)
    assert len(WRITER_SYSTEM_PROMPT) > 100
    assert "{min_words}" in WRITER_SYSTEM_PROMPT
    
    assert isinstance(WRITER_USER_TEMPLATE, str)
    assert len(WRITER_USER_TEMPLATE) > 100
    assert "{topic}" in WRITER_USER_TEMPLATE
    assert "{section_title}" in WRITER_USER_TEMPLATE
    assert "{min_words}" in WRITER_USER_TEMPLATE
    assert "{findings}" in WRITER_USER_TEMPLATE
    assert "{sources_context}" in WRITER_USER_TEMPLATE
