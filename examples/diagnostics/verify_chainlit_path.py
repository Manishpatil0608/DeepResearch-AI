import asyncio
import os
import time
import sys
from src.graph import run_research_with_persistence, list_research_threads, get_workflow_state
from src.utils.exports import ReportExporter

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')
if sys.stderr.encoding != 'utf-8':
    sys.stderr.reconfigure(encoding='utf-8')

async def main():
    topic = "What is Machine Learning?"
    thread_id = f"test_thread_{int(time.time())}"
    mode = "fast"
    
    print(f"Starting verification for topic: '{topic}'")
    print(f"Thread ID: {thread_id}")
    print(f"Mode: {mode}")
    
    start_time = time.time()
    
    try:
        # Run the research through the persistence path (this exercises AsyncSqliteSaver)
        state = await run_research_with_persistence(topic, thread_id, mode)
        
        duration = time.time() - start_time
        print(f"Research completed in {duration:.2f} seconds.")
        
        # Verify state content
        error = getattr(state, "error", None) or (state.get("error") if isinstance(state, dict) else None)
        if error:
            print(f"ERROR: Research failed with error: {error}")
            sys.exit(1)
            
        report = getattr(state, "final_report", None) or (state.get("final_report") if isinstance(state, dict) else None)
        if not report:
            print("ERROR: No report was generated.")
            sys.exit(1)
            
        print("Successfully generated final report of length:", len(report))
        
        # Verify checkpointer persistence
        threads = list_research_threads()
        print(f"Persisted threads in DB: {threads}")
        if thread_id not in threads:
            print(f"ERROR: Thread ID '{thread_id}' not found in persisted threads list!")
            sys.exit(1)
            
        # Verify state recovery from get_workflow_state
        recovered_state = await get_workflow_state(thread_id)
        if not recovered_state or not recovered_state.values:
            print("ERROR: Failed to recover workflow state from DB!")
            sys.exit(1)
        print("Successfully verified get_workflow_state recovery.")
        
        # Export PDF and Markdown to verify exporters (simulating download callbacks)
        exporter = ReportExporter()
        
        # We write to the current directory
        pdf_path = exporter.export(report, "report.pdf", "pdf")
        md_path = exporter.export(report, "report.md", "markdown")
        
        print(f"PDF generated at: {pdf_path} (size: {os.path.getsize(pdf_path)} bytes)")
        print(f"Markdown generated at: {md_path} (size: {os.path.getsize(md_path)} bytes)")
        
        if os.path.getsize(pdf_path) == 0:
            print("ERROR: PDF file is empty.")
            sys.exit(1)
            
        if os.path.getsize(md_path) == 0:
            print("ERROR: Markdown file is empty.")
            sys.exit(1)
            
        print("VERIFICATION SUCCESSFUL!")
        
    except Exception as e:
        print(f"Verification failed with exception: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
