# Contributing to DeepResearch AI

Thank you for your interest in contributing to DeepResearch AI! We welcome contributions from developers, technical writers, and researchers.

Please review the guidelines below to ensure a smooth collaboration process.

---

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md). Please report any unacceptable behavior to `manis.patil@outlook.com`.

---

## Coding Standards

### Backend (Python)
* We follow the **PEP 8** style guide.
* Use type hints for all function signatures where possible.
* Format code with standard formatting tools (e.g. `black` or `ruff`).
* Write unit tests for new features using `pytest` inside the `tests/` directory.

### Frontend (React + TypeScript)
* Use modern React hook patterns and functional components.
* Ensure TypeScript definitions are complete (avoid the `any` type unless parsing mixed dynamic API payloads).
* Follow Tailwind CSS semantic layout guidelines.
* Run compilation checks (`npm run build`) before making commits to prevent build pipeline failures.

---

## Development Setup

### 1. Backend Setup
1. Clone the repository and navigate to the directory:
   ```bash
   git clone https://github.com/manishpatil/deep-research-ai.git
   cd deep-research-ai
   ```
2. Set up a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Set up your environment variables:
   ```bash
   cp .env.example .env
   # Add your TAVILY_API_KEY, OLLAMA_HOST, and OLLAMA_MODEL (e.g. qwen3:8b)
   ```
4. Run backend tests to verify execution:
   ```bash
   pytest
   ```

### 2. Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install npm packages:
   ```bash
   npm install
   ```
3. Run the frontend development server:
   ```bash
   npm run dev
   ```

---

## Git Workflow & Commit Guidelines

We enforce clean, descriptive git commit logs to track milestones. Please structure commits matching our project phases:

### Phase 1 – Project Foundation
* `feat: initialize DeepResearch AI project structure`
* `feat: implement research pipeline architecture`
* `feat: add planner agent with structured research planning`
* `feat: integrate Tavily search engine`
* `feat: implement webpage content extraction`

### Phase 2 – Intelligence Layer
* `feat: add credibility assessment engine`
* `feat: implement deterministic research synthesizer`
* `feat: build report generation engine`
* `perf: optimize execution pipeline`
* `feat: add benchmark and performance metrics`

### Phase 3 – Backend
* `feat: create FastAPI backend service`
* `feat: implement live progress tracking`
* `feat: add report download endpoints`

### Phase 4 – Frontend
* `feat: initialize React + Vite frontend`
* `feat: build enterprise dashboard interface`
* `feat: integrate frontend with FastAPI backend`
* `fix: resolve frontend rendering and state transition issues`
* `style: redesign UI with DeepResearch AI branding`

### Phase 5 – Production
* `feat: enhance source explorer and report viewer`
* `docs: create professional documentation and architecture diagrams`
* `chore: reorganize repository for open-source release`
* `release: DeepResearch AI v1.0.0 Release Candidate`

---

## Submitting Pull Requests

1. **Create a branch**: Branch off of `main` and name it after your feature/fix (e.g., `feature/custom-llm-provider` or `bugfix/sidebar-overlap`).
2. **Write tests**: Write automated test assertions for code fixes and additions.
3. **Verify compilation**: Run local test suites and build checks:
   * Backend: `pytest`
   * Frontend: `npm run build`
4. **Open a PR**: Fill out the provided [Pull Request Template](.github/PULL_REQUEST_TEMPLATE.md) completely, link the corresponding issue, and await maintainer code reviews.
