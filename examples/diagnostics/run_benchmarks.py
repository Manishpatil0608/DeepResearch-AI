import subprocess
import re
import sys
import time
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding='utf-8')
except AttributeError:
    pass

def get_pdf_page_count(pdf_path: Path) -> int:
    try:
        content = pdf_path.read_bytes()
        # Look for Page Count tag in PDF catalog
        count_match = re.search(b'/Type\\s*/Pages\\s*/Count\\s*(\\d+)', content)
        if count_match:
            return int(count_match.group(1))
        # Fallback: Count instances of /Type /Page
        pages = re.findall(b'/Type\\s*/Page\\b', content)
        return len(pages) if pages else 1
    except Exception:
        return 1

def run_one_benchmark(topic: str) -> dict:
    print(f"\\n=========================================")
    print(f"RUNNING BENCHMARK FOR: '{topic}'")
    print(f"=========================================")
    
    cmd = ["python", "main.py", topic, "--mode", "fast", "--format", "pdf"]
    
    start_time = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    elapsed = time.time() - start_time
    
    stdout = result.stdout
    stderr = result.stderr
    
    print("STDOUT Output:")
    print(stdout)
    if stderr:
        print("STDERR Output:")
        print(stderr)
        
    metrics = {
        "topic": topic,
        "plan": "N/A",
        "search": "N/A",
        "synthesize": "N/A",
        "write_report": "N/A",
        "pdf": "N/A",
        "total": f"{elapsed:.2f} sec",
        "words": 0,
        "citations": 0,
        "sources": 0,
        "pages": 1
    }
    
    # Extract timings using regex
    plan_match = re.search(r'\\[PLAN\\] completed in ([\\d\\.]+) sec', stdout)
    if plan_match:
        metrics["plan"] = f"{plan_match.group(1)}s"
        
    search_match = re.search(r'\\[SEARCH\\] completed in ([\\d\\.]+) sec', stdout)
    if search_match:
        metrics["search"] = f"{search_match.group(1)}s"
        
    syn_match = re.search(r'\\[SYNTHESIZE\\] completed in ([\\d\\.]+) sec', stdout)
    if syn_match:
        metrics["synthesize"] = f"{syn_match.group(1)}s"
        
    write_match = re.search(r'\\[WRITE_REPORT\\] completed in ([\\d\\.]+) sec', stdout)
    if write_match:
        metrics["write_report"] = f"{write_match.group(1)}s"
        
    pdf_match = re.search(r'\\[PDF\\] completed in ([\\d\\.]+) sec', stdout)
    if pdf_match:
        metrics["pdf"] = f"{pdf_match.group(1)}s"
        
    # Read output files for content metrics
    report_md = Path("report.md")
    report_pdf = Path("report.pdf")
    
    if report_md.exists():
        md_text = report_md.read_text(encoding="utf-8")
        metrics["words"] = len(md_text.split())
        
        # Count citations like [1], [2]
        citations = re.findall(r'\\[\\d+\\]', md_text)
        metrics["citations"] = len(citations)
        
        # Count sources in the References section
        ref_match = re.search(r'## References\\n\\n(.*?)$', md_text, re.DOTALL)
        if ref_match:
            refs = re.findall(r'^\\d+\\.\\s+', ref_match.group(1), re.MULTILINE)
            metrics["sources"] = len(refs)
            
    if report_pdf.exists():
        metrics["pages"] = get_pdf_page_count(report_pdf)
        
    return metrics

def main():
    topics = ["Machine Learning", "Blockchain", "Reinforcement Learning"]
    results = []
    
    for t in topics:
        res = run_one_benchmark(t)
        results.append(res)
        
    # Write benchmark_results.md
    out_file = Path("benchmark_results.md")
    content = "# Phase 15.1 Production Hardening Benchmark Results\\n\\n"
    content += "This benchmark validates execution runtimes, report word depth, citation counts, and page lengths for Fast mode research across three test topics.\\n\\n"
    content += "## Timings and Metrics Summary\\n\\n"
    
    headers = ["Topic", "Plan", "Search", "Synthesize", "Write Report", "PDF Export", "Total Time", "Word Count", "PDF Pages", "Citations", "Sources"]
    content += f"| {' | '.join(headers)} |\\n"
    content += f"| {' | '.join(['---'] * len(headers))} |\\n"
    
    for r in results:
        row = [
            r["topic"],
            r["plan"],
            r["search"],
            r["synthesize"],
            r["write_report"],
            r["pdf"],
            r["total"],
            str(r["words"]),
            str(r["pages"]),
            str(r["citations"]),
            str(r["sources"])
        ]
        content += f"| {' | '.join(row)} |\\n"
        
    out_file.write_text(content, encoding="utf-8")
    print(f"\\nSUCCESSFULLY GENERATED benchmark_results.md")

if __name__ == '__main__':
    main()
