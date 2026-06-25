import re
from typing import Dict, Any, List
from urllib.parse import urlparse

class CredibilityScorer:
    """Score sources based on domain authority and other credibility factors."""
    
    # Trusted domains
    TRUSTED_DOMAINS = {
        '.gov', '.gov.uk', '.europa.eu', '.mil',
        '.edu', '.ac.uk', '.edu.au',
        'nature.com', 'sciencedirect.com', 'ieee.org', 'arxiv.org', 'ncbi.nlm.nih.gov',
        'reuters.com', 'bbc.com', 'nytimes.com', 'wsj.com', 'bloomberg.com',
        'github.com', 'stackoverflow.com', 'docs.', 'developer.', 'api.', 'support.',
        'w3.org', 'ietf.org', 'who.int', 'un.org', 'worldbank.org'
    }
    
    # Suspicious patterns
    SUSPICIOUS_PATTERNS = [
        r'\.(xyz|tk|ml|ga|cf|gq)$',  # Suspicious TLDs
        r'bit\.ly|tinyurl|t\.co',  # URL shorteners
        r'blogspot|wordpress\.com',  # Personal blogs (lower credibility)
    ]
    
    def score_url(self, url: str) -> Dict[str, Any]:
        """Score a URL's credibility.
        
        Returns:
            Dict with 'score' (0-100), 'factors', and 'level' (low/medium/high)
        """
        score = 50  # Base score
        factors = []
        
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            
            if parsed.scheme == 'https':
                score += 10
                factors.append("Secure connection (HTTPS)")
            
            # Check for trusted domains
            is_trusted = False
            for trusted in self.TRUSTED_DOMAINS:
                if trusted in domain:
                    score += 30
                    factors.append(f'Trusted domain: {trusted}')
                    is_trusted = True
                    break
                    
            if not is_trusted:
                for pattern in self.SUSPICIOUS_PATTERNS:
                    if re.search(pattern, domain):
                        score -= 20
                        factors.append(f'Suspicious domain pattern detected')
                        break
                        
            # Determine level
            score = max(0, min(100, score))
            if score >= 70:
                level = 'high'
            elif score >= 40:
                level = 'medium'
            else:
                level = 'low'
                
            return {
                'score': score,
                'factors': factors,
                'level': level
            }
            
        except Exception as e:
            return {
                'score': 20,
                'factors': [f"Error parsing URL: {str(e)}"],
                'level': 'low'
            }

    def score_search_results(self, results: List[Any]) -> List[Dict[str, Any]]:
        return [self.score_url(r.url) for r in results if hasattr(r, 'url')]

    def filter_by_credibility(self, results: List[Any], min_score: int = 40) -> List[Any]:
        return [r for r in results if hasattr(r, 'url') and self.score_url(r.url)['score'] >= min_score]
