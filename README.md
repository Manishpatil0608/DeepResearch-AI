# DeepResearch AI

### *Intelligent Research & Knowledge Discovery Platform*

DeepResearch AI is a production-grade, enterprise AI platform designed to automate the complete research lifecycle. The platform conducts autonomous web search, extracts raw text content, analyzes facts, evaluates source credibility, formats academic citations, and publishes publication-ready reports in PDF, HTML, and Markdown.

Developed by **Manish Patil**, DeepResearch AI bridges the gap between deep linguistic reasoning and real-time knowledge bases to provide researchers and analysts with verified, citation-rich documents in minutes.

---

## Key Features

* **AI Research Planning**: Dynamically decomposes a topic into structured research goals and search queries.
* **Multi-Stage Research Pipeline**: Choreographs state transitions from planning and search to content extraction, synthesis, and layout compile.
* **Intelligent Web Search**: Runs targeted parallel queries against Tavily API.
* **Source Credibility analysis**: Analyzes safety, authority, and reliability of scraped websites using algorithmic trust factors.
* **Deterministic Synthesis**: Extracts factual insights and maps them directly to bibliography citations, preventing AI hallucinations.
* **Multi-Format Exports**: Compiles publication-ready assets:
  * **PDF Documents**: Professional styling using WeasyPrint.
  * **HTML Webpages**: Translucent, modern web layouts via Jinja2.
  * **Markdown Reports**: Clean, portable text logs.
* **FastAPI Backend**: Asynchronous job queue with polling, memory state caching, and file download controllers.
* **React Dashboard**: Rebranded, dark-mode visual command center.
* **Live Progress Tracking**: Blinking status tracker displays active execution phases and live terminal console output.
* **Interactive Canvas Background**: Beautiful animated floating particles and neural graphs representing active intelligence grids.
* **Interactive Source Explorer**: Keyword text search and selection drawer with trust score gauges.

---

## Showcase & Demonstrations

### Screenshots

#### 1. Rebranded Web Dashboard & Landing Page
![Landing Page](images/landing_page_placeholder.png)
*Placeholder: upload `landing_page.png` to `/images` to display the rebrand dashboard screen featuring depth selectors and format toggles.*

#### 2. Live Research Progress & Terminal Logs
![Planning & Search Stages](images/progress_tracker_placeholder.png)
*Placeholder: upload `progress_tracker.png` to `/images` to showcase the glowing steps, active phase pulse alerts, and uvicorn console simulator.*

#### 3. Synthesized Insights, Source Explorer, & Report Previewer
![Completed Dashboard](images/completed_dashboard_placeholder.png)
*Placeholder: upload `completed_dashboard.png` to `/images` to illustrate stats counter animations, credibility badges, search filter drawer, and markdown viewport.*

---

### Platform Walkthrough Demo Video

A video overview showing the complete execution flow from input query to document export is located at:
* **Asset Path**: `assets/demo.mp4`

> [!TIP]
> **Professional GitHub Release Approach**: To display the video inline on your GitHub repository, upload `demo.mp4` into the `assets/` directory of your branch, or upload it to your **GitHub Releases** page and replace the reference below with the direct media URL.
> 
> ```markdown
> [[Click to Play Walkthrough Video]](https://github.com/manishpatil/deep-research-ai/raw/main/assets/demo.mp4)
> ```

---

## Technology Stack

| Layer | Technologies & Frameworks | Description |
| --- | --- | --- |
| **Frontend** | React 19, TypeScript, Tailwind CSS, Vite | Responsive layout, canvas node particles, custom glassmorphism components. |
| **Backend** | FastAPI, Uvicorn, Python 3.12+ | Async endpoints, background tasks, state management. |
| **Orchestration** | LangGraph, ContextVars | Deterministic agent state machine, thread-safe progress callbacks. |
| **Search Engine** | Tavily Search API, HTTP Crawlers | Domain scraping, content scythes, parallel search queries. |
| **Document Export** | WeasyPrint, Jinja2 Templates | Compilation of PDF, HTML, and Markdown assets. |
| **Development** | Pytest, ESBuild, TypeScript compiler | Compilation verification and testing. |

---

## System Architecture & Diagrams

### 1. Overall System Architecture
```mermaid
flowchart TD
    subgraph Client ["Client Layer (React + TS)"]
        UI["React Web Dashboard"]
        View["Report Viewer / Source Explorer"]
    end

    subgraph Server ["FastAPI Backend Server"]
        API["FastAPI Routing Engine"]
        Jobs["Background Task Worker"]
        Graph["LangGraph Orchestrator"]
        Cache["InMemory State Database"]
    end

    subgraph Agents ["Multi-Agent Pipeline"]
        Planner["Planning Agent"]
        Searcher["Scraper / Web Crawler"]
        Synthesizer["Synthesize Agent"]
        Writer["Report Writer Agent"]
        Exporter["Document Export Engine"]
    end

    subgraph LLM ["External Intelligence"]
        Ollama["Local Ollama Service"]
        Tavily["Tavily Search API"]
    end

    UI -->|POST /api/research| API
    API -->|Spawns job| Jobs
    Jobs -->|Starts workflow| Graph
    Graph -->|Store status| Cache
    API -->|GET /api/status/{id}| Cache

    Graph --> Planner
    Graph --> Searcher
    Graph --> Synthesizer
    Graph --> Writer
    Graph --> Exporter

    Planner -->|Generate plan| Ollama
    Searcher -->|Web Search| Tavily
    Synthesizer -->|Factual validation| Ollama
    Writer -->|Draft Report| Ollama
    Exporter -->|Generates assets| PDF["PDF (.pdf)"]
    Exporter -->|Generates assets| HTML["HTML (.html)"]
    Exporter -->|Generates assets| MD["Markdown (.md)"]
```

### 2. Research Pipeline
```mermaid
flowchart TD
    Start([User Request]) --> Plan[1. Planning Stage]
    Plan -->|Formulates outline & queries| Search[2. Search & Fetch Stage]
    Search -->|Crawling global indices| Content[3. Content Extraction]
    Content -->|Scrapes web pages| Cred[4. Credibility Analysis]
    Cred -->|Assess reliability factors| Synth[5. Synthesis Stage]
    Synth -->|Extracts insights & aligns citations| Write[6. Writing Stage]
    Write -->|Drafts sections & bibliographies| Export[7. Export Stage]
    Export -->|Compiles PDF/HTML/MD documents| Done([Completed])
```

### 3. Backend Architecture
```mermaid
graph TD
    Client[React Dashboard] -->|HTTP Requests| API[FastAPI Entry point]
    API -->|Polling Status| Memory[In-Memory Job States]
    API -->|Trigger Job| Background[Background Tasks Worker]
    Background -->|Runs Graph| LangGraph[LangGraph Execution State Machine]

    subgraph LangGraph Nodes
        LangGraph --> NodePlan[Planner Node]
        LangGraph --> NodeSearch[Search Node]
        LangGraph --> NodeSynth[Synthesize Node]
        LangGraph --> NodeWrite[Writer Node]
        LangGraph --> NodeExport[Exporter Node]
    end

    NodePlan -->|Prompts| Ollama[Ollama LLM Engine]
    NodeSearch -->|Query API| Tavily[Tavily Search Engine]
    NodeSynth -->|Analyze facts| Ollama
    NodeWrite -->|Draft formatting| Ollama
    NodeExport -->|Generate Files| Files[PDF / HTML / Markdown Files]
```

### 4. Frontend Component Hierarchy
```mermaid
graph TD
    App[App.tsx] --> Canvas[BackgroundCanvas]
    App --> Header[Sticky Navigation Header]
    App --> Main[Main Content Area]
    App --> Footer[Rebranded Footer]

    Main --> Landing[LandingPage]
    Main --> Tracker[ProgressTracker]
    Main --> Results[Results Panel]

    Results --> Stats[StatsCards]
    Results --> Findings[FindingsPanel]
    Results --> Downloads[DownloadCenter]
    Results --> Explorer[SourceExplorer]
    Results --> Viewer[ReportViewer]
```

### 5. Request Lifecycle
```mermaid
sequenceDiagram
    autonumber
    actor User as User
    participant Dash as React Dashboard
    participant API as FastAPI Server
    participant State as Memory Database
    participant Worker as Background Task
    participant Engine as LangGraph Workflow

    User->>Dash: Input topic & click Generate
    Dash->>API: POST /api/research {topic, mode, ...}
    API->>State: Initialize Job ID with stage "planning"
    API->>Worker: Enqueue background execution
    API-->>Dash: Return {job_id: "uuid"}
    Note over Dash: Start Polling Loop (2s interval)
    
    activate Worker
    Worker->>Engine: Start research workflow
    loop Polling
        Dash->>API: GET /api/status/{job_id}
        API->>State: Fetch status
        API-->>Dash: Return status & logs
    end

    Engine->>Engine: Process pipeline stages
    Engine->>State: Update stage ("search", "synthesize", "write")
    Engine->>Engine: Generate reports & save to job folder
    Engine->>State: Update stage to "completed"
    deactivate Worker

    Dash->>API: GET /api/report/{job_id} (Completed)
    API->>State: Fetch final results
    API-->>Dash: Return sources, findings, report content
    User->>Dash: View results & download exports
```

### 6. Report Generation Flow
```mermaid
flowchart TD
    Start[Synthesized Insights] --> RenderMD[1. Parse Markdown Content]
    RenderMD --> AlignCit[2. Align Citation Tags]
    AlignCit --> RenderHTML[3. Render HTML template via Jinja2]
    RenderHTML --> GenAssets[4. PDF generation via WeasyPrint]
    GenAssets --> Save[5. Save assets to job_id folder]
    Save --> Ready[6. FileResponse downloads available]
```

---

## Project Structure

```text
deep-research-ai/
├── .github/                      # GitHub templates config
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── PULL_REQUEST_TEMPLATE.md
├── architecture/                 # Design assets & diagrams
├── assets/                       # Rebrand walkthrough recording
│   └── demo.mp4
├── docs/                         # Audit reports & developer guides
├── examples/                     # Diagnostic validation runs
│   └── diagnostics/              # Quota & Ollama script logs
├── frontend/                     # React + Vite application
│   ├── src/
│   │   ├── components/           # UI Elements (Stats, Sources)
│   │   ├── App.tsx               # Main container & canvas
│   │   └── index.css             # Tailwinds setup & glassmorphism
│   ├── package.json
│   └── tailwind.config.js
├── images/                       # UI screenshot assets
├── reports/                      # Autonomously generated output files
├── src/                          # Backend core source files
│   ├── agents/                   # LangGraph nodes (Planner, Writer)
│   ├── exporters/                # File exporters (PDF/HTML compiler)
│   └── utils/                    # Search, Scrapers & Credibility checks
├── tests/                        # Pytest suites
├── server.py                     # FastAPI entry point
├── main.py                       # CLI application entry point
├── requirements.txt              # Backend dependencies
└── pyproject.toml                # Project configurations
```

---

## Installation & Setup

### Prerequisites
* **Python**: 3.12 or newer.
* **Node.js**: LTS version (20+).
* **Ollama**: Installed and running locally.
* **Tavily API Key**: Obtain a key from [Tavily AI](https://tavily.com).

---

### Step 1: Clone Repository
```bash
git clone https://github.com/manishpatil/deep-research-ai.git
cd deep-research-ai
```

### Step 2: Set up Backend Service
1. Initialize virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
2. Install Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment file:
   ```bash
   cp .env.example .env
   # Add your key to .env:
   # TAVILY_API_KEY=tvly-...
   ```
4. Pull the required model in Ollama:
   ```bash
   ollama pull qwen3:8b
   ```

### Step 3: Set up React Dashboard
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install npm dependencies:
   ```bash
   npm install
   ```

---

## Running the Application

### 1. Launch FastAPI Server
Run the backend server on port `8000`:
```bash
python main.py
# Alternatively, start using Uvicorn directly:
# uvicorn server:app --host 127.0.0.1 --port 8000 --reload
```

### 2. Launch React Frontend
Open another terminal, navigate to `/frontend`, and run:
```bash
npm run dev
```
Open `http://localhost:5173` in your browser.

### 3. Run Command-Line Interface (CLI)
You can run the research pipeline completely offline in your terminal:
```bash
python main.py --topic "Artificial Intelligence Ethics" --mode "fast"
```
The final reports will compile into the root `reports/` folder.

---

## API Documentation

The FastAPI service exposes the following JSON endpoints:

### 1. Trigger Research Job
* **Endpoint**: `POST /api/research`
* **Request Header**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
    "topic": "Machine Learning Breakthroughs",
    "mode": "fast",
    "report_mode": "template",
    "formats": ["pdf", "html", "markdown"]
  }
  ```
* **Response (200 OK)**:
  ```json
  {
    "job_id": "8f39b1a0-4392-b1e0-6a30495d5156",
    "status": "started"
  }
  ```

### 2. Poll Job Status
* **Endpoint**: `GET /api/status/{job_id}`
* **Response (200 OK)**:
  ```json
  {
    "job_id": "8f39b1a0-4392-b1e0-6a30495d5156",
    "status": "generating",
    "progress": 35,
    "current_stage": "search",
    "logs": [
      "Submitting research job...",
      "Planner generated outline.",
      "[SEARCH] Crawling Tavily index..."
    ]
  }
  ```

### 3. Retrieve Report Payload
* **Endpoint**: `GET /api/report/{job_id}`
* **Response (200 OK)**:
  ```json
  {
    "report_content": "# Research Report...",
    "sources": [
      {
        "query": "Machine learning",
        "title": "State of AI 2026",
        "url": "https://example.com/ai",
        "snippet": "Artificial intelligence metrics show...",
        "credibilityScore": {
          "score": 85,
          "level": "high",
          "factors": ["Default assessed credibility"]
        }
      }
    ],
    "findings": [
      {
        "finding": "Deep Learning models are scaling...",
        "source": "State of AI 2026",
        "citation": "[1]",
        "url": "https://example.com/ai"
      }
    ],
    "metrics": {
      "runtime": 75.4,
      "sourcesCount": 1,
      "findingsCount": 1,
      "citationsCount": 1
    }
  }
  ```

### 4. Download Export Document
* **Endpoint**: `GET /api/download/{job_id}/{format}`
* **Path Parameters**:
  * `job_id`: The research job UUID.
  * `format`: Export extension type (`pdf`, `html`, `markdown`).
* **Response**: Streamed attachment file download.

---

## Configuration & Parameter Tuning

The research engine adjusts its intelligence depth and document styles based on:

### 1. Research Depth (`mode`)
* **`fast`**: Queries 1-2 search terms. Optimized for rapid analysis.
* **`balanced`**: Queries 3 search indices. Standard depth setting.
* **`deep`**: Runs 5 parallel queries. Exhaustive crawl suited for academic targets.

### 2. Generation Mode (`report_mode`)
* **`template`**: Compiles report content instantly from synthesized layouts.
* **`hybrid`**: Merges outline templates with minor LLM phrasing passes.
* **`llm`**: Full text passes using Qwen/Llama over the entire content base for custom summaries.

---

## Performance Evaluation Benchmarks

*Typical pipeline execution logs on `balanced` depth using local Ollama model (Qwen 8B):*

| Phase | Task Description | Mean Runtime |
| --- | --- | --- |
| **Planner** | Structured outline and query generation | 9.40 sec |
| **Search & Fetch** | Scrapes index domains & extracts markup | 14.80 sec |
| **Synthesizer** | Credibility scoring and citation tags mapping | 18.20 sec |
| **Writer** | Compiling report content | 22.10 sec |
| **Exporter** | PDF and HTML compiling via WeasyPrint | 11.50 sec |
| **Total Pipeline** | **Autonomous workflow completion** | **76.00 sec** |

---

## Testing

DeepResearch AI has robust test suites verifying API states and agents:

### 1. Backend Testing
To run the 48 pytest validation cases:
```bash
pytest
```

### 2. Frontend Build Testing
Verify frontend compilation checklist:
```bash
cd frontend
npm run build
```

---

## Roadmap

Future enhancement milestones:
* **Authentication**: Multi-tenant user login and permission scopes.
* **Research History**: Database caching to persist user topics and dashboard logs.
* **LLM Providers**: Pluggable support for Anthropic Claude, OpenAI GPT, and Gemini API.
* **Vector Embeddings**: Local vector store indexing for deep semantic searching.
* **Streaming Responses**: Live tokens streaming for writing segments.

---

## License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

## Developer Contact

* **Developer**: Manish Patil
* **Email**: `manis.patil@outlook.com`
