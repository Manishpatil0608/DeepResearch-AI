import pytest
from src.utils.credibility import CredibilityScorer

def test_score_url():
    scorer = CredibilityScorer()
    
    # Trusted high score
    result = scorer.score_url("https://www.nature.com/articles/123")
    assert result['score'] >= 70
    assert result['level'] == 'high'
    
    # Suspicious low score
    result = scorer.score_url("http://example.xyz/bad")
    assert result['score'] <= 40
    assert result['level'] == 'low'
