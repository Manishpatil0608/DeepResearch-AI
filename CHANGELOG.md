# Changelog

All notable changes to the DeepResearch AI project will be documented in this file.

---

## [1.0.0-rc1] - 2026-06-24

This release candidate transitions the engine into a unified enterprise intelligence platform, rebranding components, adding Canvas background layers, and integrating diagnostic tools.

### Added
* **Interactive Canvas Background**: Replaced old static elements with an animated particle/neural node canvas in `App.tsx` drawing dynamic connected graphs on window resize.
* **Redesigned Sticky Header**: Built custom SVG neural logo, system health badges (`Operational`, `Connected`), and research depth mode indicators.
* **Advanced Source Explorer**: Added live keyword query input filter to dynamically isolate source cards; hostname/domain extraction; Selection transitions.
* **Scroll-Progress Tracker**: Renders scroll percentages inside `ReportViewer.tsx` linked to sticky outlines.
* **Animated Counter Module**: Configured `StatsCards.tsx` to animate runtime, source count, and citation totals.
* **Unified .gitignore**: Root level clean tracking.

### Fixed
* **Safe Credibility Parsing**: Rebuilt the credibility parser to prevent object rendering crashes inside the React virtual DOM tree.
* **Null Safety Checks**: Wrapped all mapped lists inside `Array.isArray()` checks to protect against blank-screen transitions.

---

## [0.9.0] - 2026-06-20

### Added
* FastAPI integration and server poll handlers.
* Multi-format export engine supporting `.pdf`, `.html`, and `.md` downloads.
* Structured LangGraph research agent workflow including Planner, Content Scraper, Synthesizer, and Report Writer.
* Initial React + Vite dashboard mockup structure.
