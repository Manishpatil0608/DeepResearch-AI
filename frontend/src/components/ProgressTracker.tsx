import React from 'react';
import { Loader2, CheckCircle, Clock, Search, BookOpen, PenTool, Download, Settings } from 'lucide-react';

interface ProgressTrackerProps {
  stage: string;
  logs: string[];
}

export const ProgressTracker: React.FC<ProgressTrackerProps> = ({ stage, logs }) => {
  const stageDetails: Record<string, { title: string; desc: string }> = {
    planning: { title: 'Planning', desc: 'Generating research outline and targeting search areas' },
    search: { title: 'Search & Fetch', desc: 'Crawling global web indices and extracting raw documents' },
    synthesize: { title: 'Synthesize', desc: 'Running cross-source factual validation and core extraction' },
    write: { title: 'Writing Report', desc: 'Compiling structured report sections and formal bibliographies' },
    export: { title: 'Exporting', desc: 'Publishing production-ready documents (PDF, HTML, MD)' },
    completed: { title: 'Research Complete', desc: 'All documents synthesized and exported successfully' },
  };

  const safeStage = stageDetails[stage] ?? {
    title: 'Processing Stage',
    desc: 'Communicating with DeepResearch engine...'
  };

  const steps = [
    { id: 'planning', label: 'Planning', icon: Settings, desc: 'Generating queries & outlines' },
    { id: 'search', label: 'Search & Fetch', icon: Search, desc: 'Crawling web pages & sites' },
    { id: 'synthesize', label: 'Synthesize', icon: BookOpen, desc: 'Validating & extracting insights' },
    { id: 'write', label: 'Writing Report', icon: PenTool, desc: 'Drafting reports & bibliographies' },
    { id: 'export', label: 'Exporting', icon: Download, desc: 'Generating publication assets' },
  ];

  const getStepStatus = (stepId: string) => {
    const order = ['planning', 'search', 'synthesize', 'write', 'export', 'completed'];
    const stepIdx = order.indexOf(stepId);
    const currentIdx = order.indexOf(stage);

    if (currentIdx > stepIdx) return 'completed';
    if (currentIdx === stepIdx) return 'active';
    return 'pending';
  };

  const getPercentage = () => {
    const percentages: Record<string, number> = {
      planning: 10,
      search: 35,
      synthesize: 60,
      write: 85,
      export: 95,
      completed: 100,
    };
    return percentages[stage] || 0;
  };

  return (
    <div className="max-w-4xl mx-auto space-y-8 py-8 px-4">
      {/* Status Header Card */}
      <div className="flex justify-between items-center bg-card border border-border rounded-xl p-6 glass relative overflow-hidden">
        <div className="absolute top-0 left-0 w-2.5 h-full bg-accent" />
        <div className="space-y-1.5 pl-2">
          <div className="text-[10px] text-muted uppercase tracking-widest font-extrabold">Active Engine Stage</div>
          <div className="text-lg font-extrabold text-white flex items-center gap-2">
            {stage === 'completed' ? (
              <span className="text-success flex items-center gap-2">
                <CheckCircle className="w-5 h-5" />
                <span>{safeStage.title}</span>
              </span>
            ) : (
              <>
                <Loader2 className="w-5 h-5 animate-spin text-accent" />
                <span>Running: {safeStage.title}...</span>
              </>
            )}
          </div>
          <div className="text-xs text-muted font-medium">{safeStage.desc}</div>
        </div>
        <div className="text-right space-y-1.5">
          <div className="text-[10px] text-muted uppercase tracking-widest font-extrabold font-mono">Job Progress</div>
          <div className="text-3xl font-extrabold text-accent tracking-tight">{getPercentage()}%</div>
        </div>
      </div>

      {/* Progress Bar Container */}
      <div className="w-full bg-[#020617] rounded-full h-3 overflow-hidden border border-border/80 p-0.5">
        <div
          className="bg-gradient-to-r from-accent via-indigo-500 to-secondary h-full rounded-full transition-all duration-1000 ease-out shadow-lg shadow-accent/40"
          style={{ width: `${getPercentage()}%` }}
        ></div>
      </div>

      {/* Steps Visualizer Grid */}
      <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
        {steps.map((step) => {
          const status = getStepStatus(step.id);
          const Icon = step.icon;

          return (
            <div
              key={step.id}
              className={`p-4 rounded-xl border transition-all duration-300 flex flex-col justify-between h-36 relative overflow-hidden ${
                status === 'active'
                  ? 'bg-accent/10 border-accent text-white shadow-lg shadow-accent/20 scale-[1.02]'
                  : status === 'completed'
                  ? 'bg-success/5 border-success/30 text-slate-200'
                  : 'bg-card/45 border-border/60 text-muted'
              }`}
            >
              {status === 'active' && (
                <div className="absolute top-0 left-0 w-full h-[2px] bg-gradient-to-r from-accent to-secondary animate-pulse" />
              )}
              <div className="flex justify-between items-start">
                <div
                  className={`p-2.5 rounded-xl ${
                    status === 'active'
                      ? 'bg-accent/20 text-accent animate-pulse'
                      : status === 'completed'
                      ? 'bg-success/20 text-success'
                      : 'bg-[#020617] border border-border/60 text-muted'
                  }`}
                >
                  <Icon className="w-5 h-5" />
                </div>
                {status === 'completed' ? (
                  <CheckCircle className="w-5 h-5 text-success" />
                ) : status === 'active' ? (
                  <Loader2 className="w-5 h-5 animate-spin text-accent" />
                ) : (
                  <Clock className="w-4 h-4 text-muted" />
                )}
              </div>
              <div className="space-y-1 mt-4">
                <div className="font-extrabold text-xs tracking-tight text-white">{step.label}</div>
                <div className="text-[9px] leading-relaxed text-muted font-semibold line-clamp-2">{step.desc}</div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Terminal logs panel */}
      <div className="glass rounded-xl border border-border shadow-2xl overflow-hidden">
        <div className="bg-[#0F172A] px-4 py-3.5 border-b border-border flex justify-between items-center">
          <div className="flex items-center gap-2">
            <div className="w-3 h-3 rounded-full bg-red-500/80"></div>
            <div className="w-3 h-3 rounded-full bg-yellow-500/80"></div>
            <div className="w-3 h-3 rounded-full bg-green-500/80"></div>
            <span className="text-[11px] font-mono font-bold text-muted ml-2">research-engine-stream.log</span>
          </div>
          <span className="text-[9px] font-mono text-muted/70 font-extrabold uppercase tracking-widest flex items-center gap-1.5">
            <span className="w-2 h-2 rounded-full bg-accent animate-ping" />
            LIVE PIPELINE FEED
          </span>
        </div>
        <div className="p-4 bg-[#020617]/90 font-mono text-[11px] text-slate-350 space-y-2 h-72 overflow-y-auto scrollbar-thin select-text">
          {(Array.isArray(logs) ? logs : []).map((log, index) => {
            if (typeof log !== 'string' || !log) return null;
            let color = 'text-muted';
            if (log.startsWith('[PLAN]') || log.startsWith('[SEARCH]') || log.startsWith('[SYNTHESIZE]') || log.startsWith('[WRITE]') || log.startsWith('[PDF]')) {
              color = 'text-accent font-semibold';
            } else if (log.includes('[PIPELINE_METRICS]') || log.includes('[RC_BENCHMARK]') || log.includes('[EXPORT_METRICS]')) {
              color = 'text-secondary font-bold';
            } else if (log.includes('SUCCESS') || log.includes('complete') || log.includes('Success')) {
              color = 'text-success font-semibold';
            } else if (log.includes('WARNING') || log.includes('warning') || log.includes('failed')) {
              color = 'text-amber-500 font-semibold';
            }

            return (
              <div key={index} className={`${color} leading-relaxed transition-all duration-300`}>
                <span className="text-slate-650 mr-2">[{new Date().toLocaleTimeString()}]</span>
                {log}
              </div>
            );
          })}
          {stage !== 'completed' && (
            <div className="flex items-center gap-1.5 text-accent italic font-semibold animate-pulse mt-2">
              <Loader2 className="w-3.5 h-3.5 animate-spin" />
              <span>Awaiting stream update from engine...</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
