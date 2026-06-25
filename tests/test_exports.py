import pytest
from pathlib import Path
from src.utils.exports import ReportExporter

def test_export_formats(tmp_path):
    exporter = ReportExporter()
    content = "# Title\n\nThis is **bold** text and [a link](http://example.com)."
    
    # Markdown
    md_path = exporter.export(content, str(tmp_path / "report"), format="markdown")
    assert md_path.suffix == ".md"
    assert md_path.read_text(encoding="utf-8") == content
    
    # HTML
    html_path = exporter.export(content, str(tmp_path / "report.html"), format="html")
    assert html_path.suffix == ".html"
    assert "<title>Research Report</title>" in html_path.read_text(encoding="utf-8")
    assert "<strong>bold</strong>" in html_path.read_text(encoding="utf-8")
    
    # TXT
    txt_path = exporter.export(content, str(tmp_path / "report"), format="txt")
    assert txt_path.suffix == ".txt"
    txt_content = txt_path.read_text(encoding="utf-8")
    assert "#" not in txt_content
    assert "**" not in txt_content
    assert "bold" in txt_content
    
    # PDF
    pdf_path = exporter.export(content, str(tmp_path / "report"), format="pdf")
    assert pdf_path.suffix == ".pdf"
    assert pdf_path.exists()
    assert pdf_path.stat().st_size > 0
