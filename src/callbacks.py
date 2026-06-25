from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Any, Optional, List, Callable
import asyncio

class ResearchStage(Enum):
    """Research workflow stages."""
    INITIALIZING = "initializing"
    PLANNING = "planning"
    SEARCHING = "searching"
    EXTRACTING = "extracting"
    SYNTHESIZING = "synthesizing"
    WRITING = "writing"
    COMPLETE = "complete"
    ERROR = "error"

@dataclass
class ProgressUpdate:
    """A progress update event."""
    stage: ResearchStage
    message: str
    details: Optional[str] = None
    progress_pct: Optional[float] = None  # 0-100
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)

class ProgressCallback:
    """Manages progress callbacks for research workflow."""
    
    _instance: Optional['ProgressCallback'] = None
    _callbacks: List[Callable[[ProgressUpdate], None]] = []
    _async_callbacks: List[Callable[[ProgressUpdate], Any]] = []
    _updates: List[ProgressUpdate] = []
    _current_stage: ResearchStage = ResearchStage.INITIALIZING
    
    def __new__(cls):
        """Singleton pattern to ensure one global callback manager."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._callbacks = []
            cls._instance._async_callbacks = []
            cls._instance._updates = []
            cls._instance._current_stage = ResearchStage.INITIALIZING
        return cls._instance
        
    def reset(self):
        self._updates = []
        self._current_stage = ResearchStage.INITIALIZING
        
    def register(self, callback: Callable[[ProgressUpdate], None]):
        self._callbacks.append(callback)
        
    def register_async(self, callback: Callable[[ProgressUpdate], Any]):
        self._async_callbacks.append(callback)
        
    def unregister(self, callback):
        if callback in self._callbacks:
            self._callbacks.remove(callback)
        if callback in self._async_callbacks:
            self._async_callbacks.remove(callback)
            
    def clear_callbacks(self):
        self._callbacks = []
        self._async_callbacks = []
        
    def emit(self, update: ProgressUpdate):
        self._updates.append(update)
        self._current_stage = update.stage
        
        for cb in self._callbacks:
            try:
                cb(update)
            except Exception:
                pass
                
        for cb in self._async_callbacks:
            try:
                loop = asyncio.get_event_loop()
                loop.create_task(cb(update))
            except RuntimeError:
                pass # No event loop
                
    @property
    def current_stage(self) -> ResearchStage:
        return self._current_stage
        
    @property
    def updates(self) -> List[ProgressUpdate]:
        return self._updates
        
    def emit_progress(self, stage: ResearchStage, message: str, **kwargs):
        self.emit(ProgressUpdate(stage=stage, message=message, **kwargs))
        
    def emit_planning_start(self):
        self.emit_progress(ResearchStage.PLANNING, "Starting research planning")
        
    def emit_planning_complete(self):
        self.emit_progress(ResearchStage.PLANNING, "Research plan completed", progress_pct=10.0)
        
    def emit_search_start(self, query: str):
        self.emit_progress(ResearchStage.SEARCHING, f"Searching for: {query}")
        
    def emit_search_results(self, count: int):
        self.emit_progress(ResearchStage.SEARCHING, f"Found {count} results")
        
    def emit_extraction_start(self, url: str):
        self.emit_progress(ResearchStage.EXTRACTING, f"Extracting content from {url}")
        
    def emit_extraction_complete(self):
        self.emit_progress(ResearchStage.EXTRACTING, "Content extraction complete", progress_pct=40.0)
        
    def emit_synthesis_start(self):
        self.emit_progress(ResearchStage.SYNTHESIZING, "Synthesizing research findings")
        
    def emit_synthesis_progress(self, finding: str):
        self.emit_progress(ResearchStage.SYNTHESIZING, f"Synthesizing: {finding}")
        
    def emit_synthesis_complete(self):
        self.emit_progress(ResearchStage.SYNTHESIZING, "Synthesis complete", progress_pct=70.0)
        
    def emit_writing_start(self, section: str):
        self.emit_progress(ResearchStage.WRITING, f"Writing section: {section}")
        
    def emit_writing_section(self, section: str):
        self.emit_progress(ResearchStage.WRITING, f"Completed section: {section}")
        
    def emit_writing_complete(self):
        self.emit_progress(ResearchStage.WRITING, "Report writing complete", progress_pct=95.0)
        
    def emit_complete(self):
        self.emit_progress(ResearchStage.COMPLETE, "Research workflow complete", progress_pct=100.0)
        
    def emit_error(self, message: str, details: str = None):
        self.emit_progress(ResearchStage.ERROR, message, details=details)

# Global progress callback instance
progress_callback = ProgressCallback()
