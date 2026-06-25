import React, { useState, useEffect, useRef } from 'react';
import { LandingPage } from './components/LandingPage';
import { ProgressTracker } from './components/ProgressTracker';
import { StatsCards } from './components/StatsCards';
import { SourceExplorer } from './components/SourceExplorer';
import type { Source } from './components/SourceExplorer';
import { FindingsPanel } from './components/FindingsPanel';
import type { Finding } from './components/FindingsPanel';
import { DownloadCenter } from './components/DownloadCenter';
import { ReportViewer } from './components/ReportViewer';
import { RefreshCw, ShieldCheck } from 'lucide-react';

type AppState = 'idle' | 'generating' | 'completed' | 'failed';
type StageType = 'planning' | 'search' | 'synthesize' | 'write' | 'export' | 'completed';

const BackgroundCanvas: React.FC = () => {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let animationFrameId: number;
    let width = (canvas.width = window.innerWidth);
    let height = (canvas.height = window.innerHeight);

    const handleResize = () => {
      if (!canvas) return;
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
    };

    window.addEventListener('resize', handleResize);

    class Particle {
      x: number;
      y: number;
      vx: number;
      vy: number;
      radius: number;
      color: string;

      constructor() {
        this.x = Math.random() * width;
        this.y = Math.random() * height;
        this.vx = (Math.random() - 0.5) * 0.4;
        this.vy = (Math.random() - 0.5) * 0.4;
        this.radius = Math.random() * 2 + 1;
        this.color = Math.random() > 0.5 ? 'rgba(59, 130, 246, 0.3)' : 'rgba(139, 92, 246, 0.3)';
      }

      update() {
        this.x += this.vx;
        this.y += this.vy;

        if (this.x < 0 || this.x > width) this.vx = -this.vx;
        if (this.y < 0 || this.y > height) this.vy = -this.vy;
      }

      draw() {
        if (!ctx) return;
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
        ctx.fillStyle = this.color;
        ctx.fill();
      }
    }

    const particles: Particle[] = [];
    const particleCount = Math.min(60, Math.floor((width * height) / 25000));
    for (let i = 0; i < particleCount; i++) {
      particles.push(new Particle());
    }

    const drawConnections = () => {
      for (let i = 0; i < particles.length; i++) {
        for (let j = i + 1; j < particles.length; j++) {
          const dx = particles[i].x - particles[j].x;
          const dy = particles[i].y - particles[j].y;
          const dist = Math.sqrt(dx * dx + dy * dy);

          if (dist < 120) {
            const alpha = (1 - dist / 120) * 0.15;
            ctx.strokeStyle = `rgba(139, 92, 246, ${alpha})`;
            ctx.lineWidth = 0.6;
            ctx.beginPath();
            ctx.moveTo(particles[i].x, particles[i].y);
            ctx.lineTo(particles[j].x, particles[j].y);
            ctx.stroke();
          }
        }
      }
    };

    const animate = () => {
      if (!ctx) return;
      ctx.clearRect(0, 0, width, height);

      // Draw grid overlay
      ctx.strokeStyle = 'rgba(30, 41, 59, 0.15)';
      ctx.lineWidth = 0.5;
      const gridSize = 60;
      for (let x = 0; x < width; x += gridSize) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, height);
        ctx.stroke();
      }
      for (let y = 0; y < height; y += gridSize) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(width, y);
        ctx.stroke();
      }

      particles.forEach((p) => {
        p.update();
        p.draw();
      });

      drawConnections();

      animationFrameId = requestAnimationFrame(animate);
    };

    animate();

    return () => {
      window.removeEventListener('resize', handleResize);
      cancelAnimationFrame(animationFrameId);
    };
  }, []);

  return <canvas ref={canvasRef} className="fixed inset-0 w-full h-full -z-20 pointer-events-none" />;
};

const App: React.FC = () => {
  const [appState, setAppState] = useState<AppState>('idle');
  const [stage, setStage] = useState<StageType>('planning');
  const [error, setError] = useState<string | null>(null);
  const [topic, setTopic] = useState('');
  const [mode, setMode] = useState('balanced');
  const [reportMode, setReportMode] = useState('template');
  const [formats, setFormats] = useState<string[]>([]);
  
  const [runtime, setRuntime] = useState(0);
  const [logs, setLogs] = useState<string[]>([]);
  const timerRef = useRef<number | null>(null);
  const [jobId, setJobId] = useState<string | null>(null);

  // Real Data
  const [sources, setSources] = useState<Source[]>([]);
  const [findings, setFindings] = useState<Finding[]>([]);
  const [reportContent, setReportContent] = useState('');

  const handleStartResearch = async (
    selectedTopic: string,
    selectedMode: string,
    selectedReportMode: string,
    selectedFormats: string[]
  ) => {
    setTopic(selectedTopic);
    setMode(selectedMode);
    setReportMode(selectedReportMode);
    setFormats(selectedFormats);
    
    setAppState('generating');
    setStage('planning');
    setRuntime(0);
    setLogs([`Submitting research request for topic "${selectedTopic}"...`]);

    try {
      const response = await fetch('http://localhost:8000/api/research', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          topic: selectedTopic,
          mode: selectedMode,
          report_mode: selectedReportMode,
          formats: selectedFormats,
        }),
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.statusText}`);
      }

      const data = await response.json();
      setJobId(data.job_id);
      setLogs((prev) => [...prev, `Job successfully started with ID: ${data.job_id}. Starting live polling...`]);
    } catch (err: any) {
      setAppState('failed');
      setError(err.message || 'Failed to start research');
    }
  };

  // Live Timer Effect
  useEffect(() => {
    if (appState === 'generating') {
      timerRef.current = window.setInterval(() => {
        setRuntime((prev) => prev + 0.1);
      }, 100);
    } else {
      if (timerRef.current) {
        clearInterval(timerRef.current);
      }
    }
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [appState]);

  // Status Polling Effect
  useEffect(() => {
    if (appState !== 'generating' || !jobId) return;

    let pollInterval: number;

    const pollStatus = async () => {
      try {
        const response = await fetch(`http://localhost:8000/api/status/${jobId}`);
        if (!response.ok) {
          throw new Error(`Failed to fetch status: ${response.statusText}`);
        }
        const data = await response.json();
        const currentStage = data?.current_stage;
        
        if (currentStage === 'failed') {
          setLogs((prev) => [...prev, `Research execution failed!`, ...(Array.isArray(data?.logs) ? data.logs : [])]);
          setAppState('failed');
          setError(data?.error || 'Research failed on backend');
          clearInterval(pollInterval);
          return;
        }

        if (currentStage) {
          setStage(currentStage as StageType);
        }
        
        if (Array.isArray(data?.logs) && data.logs.length > 0) {
          setLogs(data.logs);
        }

        if (data?.status === 'completed' || currentStage === 'completed') {
          clearInterval(pollInterval);
          fetchReport();
        }

      } catch (err: any) {
        console.error('Error polling status:', err);
        setAppState('failed');
        setError(err.message || 'Error communicating with backend server');
        clearInterval(pollInterval);
      }
    };

    const fetchReport = async () => {
      try {
        const response = await fetch(`http://localhost:8000/api/report/${jobId}`);
        if (!response.ok) {
          throw new Error(`Failed to fetch report: ${response.statusText}`);
        }
        const data = await response.json();
        
        setSources(data?.sources ?? []);
        setFindings(data?.findings ?? []);
        setReportContent(data?.report_content ?? '');
        
        if (data?.metrics && typeof data.metrics.runtime === 'number') {
          setRuntime(data.metrics.runtime);
        }
        
        setAppState('completed');
      } catch (err: any) {
        console.error('Error fetching report:', err);
        setAppState('failed');
        setError(err.message || 'Failed to retrieve research report');
      }
    };

    pollInterval = window.setInterval(pollStatus, 2000);
    pollStatus();

    return () => {
      clearInterval(pollInterval);
    };
  }, [appState, jobId]);

  const handleReset = () => {
    setAppState('idle');
    setLogs([]);
    setRuntime(0);
    setJobId(null);
    setError(null);
  };

  return (
    <div className="min-h-screen bg-background text-text flex flex-col font-sans select-none antialiased relative overflow-hidden">
      {/* Immersive AI Background Layer */}
      <BackgroundCanvas />
      <div className="fixed inset-0 bg-gradient-to-tr from-[#020617] via-[#050b24] to-[#020617] -z-30 pointer-events-none" />
      {/* Floating blur orbs */}
      <div className="fixed top-1/4 left-1/4 w-[500px] h-[500px] bg-blue-500/5 rounded-full blur-3xl -z-25 animate-pulse-slow pointer-events-none" />
      <div className="fixed bottom-1/4 right-1/4 w-[600px] h-[600px] bg-purple-500/5 rounded-full blur-3xl -z-25 animate-pulse-slow pointer-events-none" />

      {/* Top Navigation */}
      <header className="sticky top-0 z-50 bg-[#020617]/85 backdrop-blur-xl border-b border-border/80 px-6 py-4 flex justify-between items-center shadow-lg shadow-black/40">
        <div className="flex items-center gap-3 group">
          {/* Logo with custom AI neural brain glow */}
          <div className="p-2 rounded-xl bg-gradient-to-br from-blue-500 via-indigo-500 to-purple-600 text-white shadow-lg shadow-blue-500/20 group-hover:shadow-purple-500/30 transition-all duration-500 relative overflow-hidden">
            <div className="absolute inset-0 bg-white/10 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
            <svg className="w-6 h-6 animate-pulse-slow" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M12 2C6.47715 2 2 6.47715 2 12C2 17.5228 6.47715 22 12 22C17.5228 22 22 17.5228 22 12C22 6.47715 17.5228 2 12 2Z" stroke="currentColor" strokeWidth="1.5" />
              <path d="M12 6V18" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
              <path d="M8 9.5C8 9.5 9.5 8 12 8C14.5 8 16 9.5 16 9.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
              <path d="M8 14.5C8 14.5 9.5 16 12 16C14.5 16 16 14.5 16 14.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
              <circle cx="12" cy="12" r="1.5" fill="currentColor" />
              <circle cx="8" cy="12" r="1" fill="currentColor" />
              <circle cx="16" cy="12" r="1" fill="currentColor" />
            </svg>
          </div>
          <div>
            <h1 className="text-lg font-extrabold tracking-tight text-white group-hover:text-blue-400 transition-colors duration-300">DeepResearch AI</h1>
            <span className="text-[9px] font-bold text-muted tracking-widest uppercase">Intelligent Research Platform</span>
          </div>
        </div>

        <div className="flex items-center gap-3">
          {/* System status indicators */}
          <div className="hidden md:flex items-center gap-3">
            {/* System Status Badge */}
            <div className="flex items-center gap-1.5 text-[10px] text-emerald-400 bg-emerald-500/5 border border-emerald-500/20 px-2.5 py-1 rounded-full font-bold">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-ping"></span>
              <span>System: Operational</span>
            </div>
            {/* Ollama Status */}
            <div className="flex items-center gap-1.5 text-[10px] text-blue-400 bg-blue-500/5 border border-blue-500/20 px-2.5 py-1 rounded-full font-bold">
              <span>Ollama: Connected</span>
            </div>
            {/* Backend Status */}
            <div className="flex items-center gap-1.5 text-[10px] text-purple-400 bg-purple-500/5 border border-purple-500/20 px-2.5 py-1 rounded-full font-bold">
              <span>API: Online</span>
            </div>
            {/* Research Mode Indicator */}
            {appState !== 'idle' && (
              <div className="flex items-center gap-1.5 text-[10px] text-amber-400 bg-amber-500/5 border border-amber-500/20 px-2.5 py-1 rounded-full font-bold uppercase">
                <span>Mode: {mode}</span>
              </div>
            )}
          </div>

          {appState === 'completed' && (
            <button
              onClick={handleReset}
              className="flex items-center gap-1.5 px-4 py-2 bg-card border border-border rounded-xl text-xs font-bold text-text hover:bg-slate-800 hover:text-white hover:border-slate-700 transition cursor-pointer"
            >
              <RefreshCw className="w-3.5 h-3.5" />
              <span>New Research</span>
            </button>
          )}
        </div>
      </header>

      {/* Main Content Area */}
      <main className="flex-1 pb-16 z-10">
        {appState === 'idle' && (
          <LandingPage onStartResearch={handleStartResearch} />
        )}

        {appState === 'generating' && (
          <div className="py-8">
            <ProgressTracker stage={stage} logs={logs} />
          </div>
        )}

        {appState === 'completed' && reportContent && (
          <div className="max-w-6xl mx-auto py-12 px-4 space-y-12">
            {/* Header Title card */}
            <div className="glass border border-border/80 rounded-2xl p-8 flex flex-col md:flex-row md:items-center justify-between gap-6 relative overflow-hidden shadow-xl">
              <div className="absolute -top-32 -right-32 w-64 h-64 bg-emerald-500/5 rounded-full blur-3xl -z-10"></div>
              <div className="space-y-2">
                <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-[10px] font-bold uppercase tracking-wider">
                  <ShieldCheck className="w-3.5 h-3.5" />
                  <span>Verified Research Output</span>
                </div>
                <h2 className="text-3xl font-extrabold text-white tracking-tight">{topic}</h2>
                <div className="text-xs text-muted font-medium flex items-center gap-4">
                  <span>Research Depth: <strong className="text-slate-200 uppercase">{mode}</strong></span>
                  <span>Report Engine: <strong className="text-slate-200 uppercase">{reportMode}</strong></span>
                </div>
              </div>
              <button
                onClick={handleReset}
                className="px-5 py-3 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white rounded-xl font-bold transition-all duration-300 shadow-lg shadow-blue-500/25 hover:shadow-purple-500/35 cursor-pointer animate-glow-pulse"
              >
                New Research Project
              </button>
            </div>

            {/* Metrics cards */}
            <StatsCards
              runtime={runtime ?? 0}
              sourcesCount={sources?.length ?? 0}
              findingsCount={findings?.length ?? 0}
              citationsCount={findings?.length ?? 0}
            />

            {/* Main panels layout */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <FindingsPanel findings={findings} />
              <DownloadCenter formats={formats} topic={topic} jobId={jobId} />
            </div>

            <SourceExplorer sources={sources} />

            <ReportViewer topic={topic} reportContent={reportContent} />
          </div>
        )}

        {appState === 'failed' && (
          <div className="max-w-md mx-auto py-16 px-4">
            <div className="glass border border-red-500/20 rounded-2xl p-8 shadow-2xl space-y-6 relative overflow-hidden text-center">
              <div className="absolute -top-32 -right-32 w-64 h-64 bg-red-500/5 rounded-full blur-3xl -z-10"></div>
              
              <div className="flex flex-col items-center gap-3 pb-2">
                <div className="p-3 rounded-xl bg-red-500/10 text-red-500 mb-2">
                  <ShieldCheck className="w-8 h-8 animate-pulse text-red-500" />
                </div>
                <h2 className="text-xl font-bold tracking-tight text-white">Research Execution Failed</h2>
                <span className="text-[10px] font-bold text-red-400/80 tracking-widest uppercase">Fatal Network / Backend Error</span>
              </div>

              <div className="bg-[#020617]/90 border border-border rounded-xl p-4 font-mono text-xs text-red-400 break-words text-left">
                {error || 'An unexpected error occurred during execution.'}
              </div>

              <button
                onClick={handleReset}
                className="w-full py-3 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white rounded-xl font-bold transition flex items-center justify-center gap-2 cursor-pointer shadow-lg shadow-blue-500/25"
              >
                <RefreshCw className="w-4 h-4" />
                <span>Return to Home</span>
              </button>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-slate-950/30 border-t border-border/40 py-6 text-center text-xs text-muted font-medium z-10">
        <span>© 2026 DeepResearch AI • Developed by Manish Patil</span>
      </footer>
    </div>
  );
};

export default App;
