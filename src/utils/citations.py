import re
from typing import List

class CitationFormatter:
    """Format citations in different academic styles."""
    
    def __init__(self):
        self.styles = ['apa', 'mla', 'chicago', 'ieee']
        
    def format_apa(self, url: str, title: str = "", author: str = "", date: str = "") -> str:
        """Format citation in APA style."""
        if author and date:
            return f"{author} ({date}). {title}. Retrieved from {url}"
        elif title:
            return f"{title}. Retrieved from {url}"
        return f"Retrieved from {url}"

    def format_mla(self, url: str, title: str = "", author: str = "", date: str = "") -> str:
        if author and date:
            return f'{author}. "{title}." {date}. {url}.'
        elif title:
            return f'"{title}." {url}.'
        return f"{url}."

    def format_chicago(self, url: str, title: str = "", author: str = "", date: str = "") -> str:
        if author and date:
            return f'{author}. "{title}." {date}. {url}.'
        elif title:
            return f'"{title}." {url}.'
        return f"{url}."

    def format_ieee(self, url: str, title: str = "", author: str = "", date: str = "") -> str:
        if author and date:
            return f'{author}, "{title}," {date}. [Online]. Available: {url}.'
        elif title:
            return f'"{title}," [Online]. Available: {url}.'
        return f"[Online]. Available: {url}."

    def format_references_section(
        self,
        urls: List[str],
        style: str = 'apa',
        search_results: List = None
    ) -> str:
        if not urls:
            return ""
            
        style = style.lower() if style.lower() in self.styles else 'apa'
        
        section = "## References\n\n"
        for i, url in enumerate(urls, 1):
            title = ""
            if search_results:
                for result in search_results:
                    if hasattr(result, 'url') and result.url == url:
                        title = getattr(result, 'title', "")
                        break
            
            if style == 'apa':
                citation = self.format_apa(url, title)
            elif style == 'mla':
                citation = self.format_mla(url, title)
            elif style == 'chicago':
                citation = self.format_chicago(url, title)
            else: # ieee
                citation = self.format_ieee(url, title)
                
            section += f"{i}. {citation}\n"
            
        return section
        
    def update_report_citations(
        self,
        report_content: str,
        style: str = 'apa',
        search_results: List = None
    ) -> str:
        urls = []
        if search_results:
            urls = [res.url for res in search_results if hasattr(res, 'url')]
            
        new_references = self.format_references_section(urls, style, search_results)
        
        if '## References' in report_content:
            updated_report = re.sub(
                r'## References\n\n.*?(?=\n##|\Z)',
                new_references,
                report_content,
                flags=re.DOTALL
            )
            return updated_report
        else:
            return f"{report_content}\n\n{new_references}"
