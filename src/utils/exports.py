from pathlib import Path
import markdown
import re
import html
import time
from reportlab.pdfgen import canvas
from reportlab.platypus import Flowable, SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib import colors

# Global headings page number registry for TOC
heading_pages = {}

class HeadingPageTracker(Flowable):
    """Flowable page tracker to record where each outline header is drawn."""
    def __init__(self, title: str):
        Flowable.__init__(self)
        self.title = title
    def draw(self):
        heading_pages[self.title] = self.canv.getPageNumber()

class NumberedCanvas(canvas.Canvas):
    """Two-pass canvas to draw running headers, dynamic TOC on page 2, and page counts in footer."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []
        self.headings_list = []
        self.title_text = "Research Report"

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_decorations(self, page_count):
        if self._pageNumber == 1:
            return  # Skip cover page
            
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#718096"))
        
        # Running Header
        self.drawString(54, 755, f"Deep Research Report: {self.title_text[:50]}")
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.5)
        self.line(54, 747, letter[0] - 54, 747)
        
        # Render Table of Contents on Page 2
        if self._pageNumber == 2:
            self.setFont("Helvetica-Bold", 18)
            self.setFillColor(colors.HexColor("#1A365D"))
            self.drawString(54, 700, "Table of Contents")
            
            self.setFont("Helvetica", 10)
            self.setFillColor(colors.HexColor("#2D3748"))
            y = 650
            for idx, h in enumerate(self.headings_list, 1):
                p_num = heading_pages.get(h, 3)
                line_text = f"{idx}. {h}"
                self.drawString(54, y, line_text)
                
                # Draw page page number and dots
                p_str = f"Page {p_num}"
                self.drawRightString(letter[0] - 54, y, p_str)
                
                dots_x_start = 54 + self.stringWidth(line_text, "Helvetica", 10) + 10
                dots_x_end = letter[0] - 54 - self.stringWidth(p_str, "Helvetica", 10) - 10
                if dots_x_end > dots_x_start:
                    dots = "." * int((dots_x_end - dots_x_start) / self.stringWidth(".", "Helvetica", 10))
                    self.drawString(dots_x_start, y, dots)
                    
                y -= 25
                if y < 80:
                    break
        else:
            # Footer page numbering
            page_text = f"Page {self._pageNumber} of {page_count}"
            self.drawRightString(letter[0] - 54, 40, page_text)
            
        self.restoreState()


def clean_markdown(content: str) -> str:
    """Clean and normalize report markdown formatting, stripping duplicated headings and separator spam."""
    if not content:
        return ""
    lines = content.split('\n')
    cleaned_lines = []
    last_heading = None
    
    for line in lines:
        stripped = line.strip()
        
        # Remove separator lines or separator spam (e.g. ## =====, ===, ----)
        if re.match(r'^(#+\s*)?[=\-\*\_]{3,}\s*$', stripped):
            continue
        if re.match(r'^#+\s*$', stripped):
            continue
            
        # Detect headings
        heading_match = re.match(r'^(#+)\s*(.*)$', stripped)
        if heading_match:
            level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()
            
            # Avoid duplicate header titles on consecutive lines
            if heading_text == last_heading:
                continue
            last_heading = heading_text
            
            # Normalize outline section headers
            if level == 1 and cleaned_lines:
                cleaned_lines.append(f"## {heading_text}")
            else:
                cleaned_lines.append(f"{'#' * level} {heading_text}")
        else:
            if stripped == last_heading:
                continue
            cleaned_lines.append(line)
            
    text = "\n".join(cleaned_lines)
    text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)
    
    # Ensure there is a single blank line before and after headers
    text = re.sub(r'([^\n])\n(##+ [^\n]+)', r'\1\n\n\2', text)
    text = re.sub(r'(##+ [^\n]+)\n([^\n])', r'\1\n\n\2', text)
    
    return text.strip()


class ReportExporter:
    """Export reports to various formats."""
    
    def __init__(self):
        self.supported_formats = ['markdown', 'html', 'txt', 'pdf']
        
    def export_markdown(self, content: str, output_path: Path) -> Path:
        """Export as markdown."""
        output_path.write_text(content, encoding='utf-8')
        return output_path
        
    def export_html(self, content: str, output_path: Path) -> Path:
        """Export as HTML with dark mode, clickable TOC, responsive layout, and citation links."""
        # Clickable TOC from headings
        headings = re.findall(r'^##\s+(.*)$', content, flags=re.MULTILINE)
        toc_html = '<div class="toc"><h3>Table of Contents</h3><ul>'
        for h in headings:
            slug = re.sub(r'[^a-z0-9\-]', '', h.lower().replace(' ', '-'))
            toc_html += f'<li><a href="#{slug}">{h}</a></li>'
        toc_html += '</ul></div>'
        
        # Render markdown to HTML
        html_body = markdown.markdown(
            content,
            extensions=['extra', 'codehilite', 'tables']
        )
        
        # Inject heading IDs for TOC links
        for h in headings:
            slug = re.sub(r'[^a-z0-9\-]', '', h.lower().replace(' ', '-'))
            html_body = html_body.replace(f'<h2>{h}</h2>', f'<h2 id="{slug}">{h}</h2>')
            
        # Convert citation numbers to clickable links
        html_body = re.sub(r'\[(\d+)\]', r'<a href="#ref-\1">[\1]</a>', html_body)
        
        # Add IDs to References section list items
        def add_ref_id(match):
            num = match.group(1)
            text = match.group(2)
            return f'<p id="ref-{num}"><b>{num}.</b> {text}</p>'
        html_body = re.sub(r'<p>(\d+)\.\s+(.*?)</p>', add_ref_id, html_body)
        
        full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Research Report</title>
    <style>
        :root {{
            --bg-color: #1a202c;
            --text-color: #e2e8f0;
            --primary-color: #63b3ed;
            --secondary-color: #4a5568;
            --card-bg: #2d3748;
            --link-color: #90cdf4;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            line-height: 1.7;
            background-color: var(--bg-color);
            color: var(--text-color);
            max-width: 800px;
            margin: 0 auto;
            padding: 40px 20px;
        }}
        h1, h2, h3, h4 {{
            color: var(--primary-color);
            margin-top: 1.5em;
            margin-bottom: 0.5em;
            font-weight: 700;
        }}
        h1 {{ border-bottom: 2px solid var(--secondary-color); padding-bottom: 10px; }}
        a {{ color: var(--link-color); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        pre {{ background-color: var(--card-bg); padding: 15px; border-radius: 8px; overflow-x: auto; }}
        code {{ font-family: SFMono-Regular, Consolas, monospace; font-size: 0.9em; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ border: 1px solid var(--secondary-color); padding: 12px; text-align: left; }}
        th {{ background-color: var(--card-bg); }}
        .toc {{
            background-color: var(--card-bg);
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 30px;
        }}
        .toc ul {{ list-style-type: none; padding-left: 20px; }}
        .toc li {{ margin-bottom: 8px; }}
    </style>
</head>
<body>
{toc_html}
{html_body}
</body>
</html>"""
        output_path.write_text(full_html, encoding='utf-8')
        return output_path
        
    def export_txt(self, content: str, output_path: Path) -> Path:
        # Remove markdown formatting
        text = content
        text = re.sub(r'^#+\s+', '', text, flags=re.MULTILINE)
        text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
        text = re.sub(r'\*(.*?)\*', r'\1', text)
        text = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', text)
        output_path.write_text(text, encoding='utf-8')
        return output_path

    def export_pdf(self, content: str, output_path: Path) -> Path:
        """Export as PDF with styling, cover page, Table of Contents, page numbers, and citations."""
        # Reset dynamic page tracker registry
        heading_pages.clear()
        
        # Setup document template
        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=letter,
            rightMargin=54,
            leftMargin=54,
            topMargin=54,
            bottomMargin=54
        )
        
        styles = getSampleStyleSheet()
        
        # Custom styles definition
        title_style = ParagraphStyle(
            'CoverTitle',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=26,
            leading=32,
            textColor=colors.HexColor("#1A365D"),
            spaceAfter=15,
            alignment=TA_CENTER
        )
        subtitle_style = ParagraphStyle(
            'CoverSubtitle',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=14,
            leading=18,
            textColor=colors.HexColor("#4A5568"),
            spaceAfter=40,
            alignment=TA_CENTER
        )
        meta_style = ParagraphStyle(
            'CoverMeta',
            parent=styles['Normal'],
            fontName='Helvetica-Oblique',
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#718096"),
            spaceAfter=10,
            alignment=TA_CENTER
        )
        h1_style = ParagraphStyle(
            'ReportH1',
            parent=styles['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=16,
            leading=20,
            textColor=colors.HexColor("#2B6CB0"),
            spaceBefore=18,
            spaceAfter=10,
            keepWithNext=True
        )
        h2_style = ParagraphStyle(
            'ReportH2',
            parent=styles['Heading3'],
            fontName='Helvetica-Bold',
            fontSize=12,
            leading=16,
            textColor=colors.HexColor("#2D3748"),
            spaceBefore=14,
            spaceAfter=8,
            keepWithNext=True
        )
        body_style = ParagraphStyle(
            'ReportBody',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#2D3748"),
            spaceAfter=10,
            alignment=TA_JUSTIFY
        )
        bullet_style = ParagraphStyle(
            'ReportBullet',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#2D3748"),
            leftIndent=20,
            firstLineIndent=-10,
            spaceAfter=6
        )
        
        story = []
        lines = content.split('\n')
        topic = "Research Report"
        
        # Extract title from the first header
        for line in lines:
            if line.startswith('##') or line.startswith('#'):
                topic = line.replace('#', '').strip()
                break
                
        # 1. Title/Cover Page
        story.append(Spacer(1, 100))
        story.append(Paragraph(html.escape(topic), title_style))
        story.append(Spacer(1, 10))
        story.append(Paragraph("Deep Research Intelligence Report", subtitle_style))
        story.append(Spacer(1, 200))
        story.append(Paragraph(f"Date: {time.strftime('%Y-%m-%d')}", meta_style))
        story.append(Paragraph("Generated by Deep Research Agent v2.1", meta_style))
        story.append(PageBreak())
        
        # 2. Table of Contents Reservation (Page 2)
        story.append(Spacer(1, 100))
        story.append(PageBreak())
        
        # Dynamic TOC headings scan
        headings = []
        for line in lines:
            line_str = line.strip()
            if line_str.startswith('## '):
                headings.append(line_str[3:].strip())
        
        # Helper to convert markdown bold/italic/link to ReportLab tags safely
        def md_to_xml(text):
            escaped = html.escape(text.strip())
            escaped = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', escaped)
            escaped = re.sub(r'\*(.*?)\*', r'<i>\1</i>', escaped)
            escaped = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2"><font color="#2B6CB0"><u>\1</u></font></a>', escaped)
            return escaped
            
        current_block = []
        current_type = None  # 'body', 'bullet', 'h1', 'h2'
        
        def commit_block():
            nonlocal current_block, current_type
            if not current_block:
                return
            block_text = " ".join(current_block)
            xml_text = md_to_xml(block_text)
            
            if current_type == 'h1':
                story.append(Paragraph(xml_text, h1_style))
            elif current_type == 'h2':
                story.append(Paragraph(xml_text, h2_style))
            elif current_type == 'bullet':
                story.append(Paragraph(xml_text, bullet_style))
            else:
                story.append(Paragraph(xml_text, body_style))
                
            current_block = []
            current_type = None
 
        for line in lines:
            line_str = line.strip()
            if not line_str:
                commit_block()
                continue
                
            if line_str.startswith('## '):
                commit_block()
                title_text = line_str[3:].strip()
                current_type = 'h1'
                current_block.append(title_text)
                commit_block()
                # Insert Heading page tracker flowable
                story.append(HeadingPageTracker(title_text))
            elif line_str.startswith('### '):
                commit_block()
                current_type = 'h2'
                current_block.append(line_str[4:])
                commit_block()
            elif line_str.startswith('- ') or line_str.startswith('* '):
                commit_block()
                current_type = 'bullet'
                current_block.append(line_str[2:])
                commit_block()
            else:
                if current_type in ['h1', 'h2', 'bullet']:
                    commit_block()
                current_type = 'body'
                current_block.append(line_str)
                
        commit_block()
        
        # Instantiate and configure custom two-pass NumberedCanvas
        class TOCNumberedCanvas(NumberedCanvas):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.headings_list = headings
                self.title_text = topic
                
        doc.build(story, canvasmaker=TOCNumberedCanvas)
        return output_path
        
    def export(self, content: str, output_path: str, format: str = 'markdown') -> Path:
        # Clean markdown formatting first for all exports
        content = clean_markdown(content)
        
        format = format.lower()
        if format not in self.supported_formats:
            format = 'markdown'
            
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        # Adjust file extension
        if format == 'html' and not path.suffix == '.html':
            path = path.with_suffix('.html')
        elif format == 'txt' and not path.suffix == '.txt':
            path = path.with_suffix('.txt')
        elif format == 'pdf' and not path.suffix == '.pdf':
            path = path.with_suffix('.pdf')
        elif format == 'markdown' and not path.suffix in ['.md', '.markdown']:
            path = path.with_suffix('.md')
            
        if format == 'html':
            return self.export_html(content, path)
        elif format == 'txt':
            return self.export_txt(content, path)
        elif format == 'pdf':
            return self.export_pdf(content, path)
        else:
            return self.export_markdown(content, path)
