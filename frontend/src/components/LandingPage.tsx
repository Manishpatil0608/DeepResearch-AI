import React, { useState } from 'react';
import { Sparkles, Activity, CheckCircle2 } from 'lucide-react';


interface LandingPageProps {
  onStartResearch: (topic: string, mode: string, reportMode: string, formats: string[]) => void;
}

export const LandingPage: React.FC<LandingPageProps> = ({ onStartResearch }) => {
  const [topic, setTopic] = useState('');
  const [mode, setMode] = useState('balanced');
  const [reportMode, setReportMode] = useState('template');
  const [formats, setFormats] = useState<string[]>(['pdf', 'markdown']);

  const handleFormatToggle = (format: string) => {
    if (formats.includes(format)) {
      if (formats.length > 1) {
        setFormats(formats.filter((f) => f !== format));
      }
    } else {
      setFormats([...formats, format]);
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (topic.trim()) {
      onStartResearch(topic, mode, reportMode, formats);
    }
  };

  const features = [
    'Real-Time Research',
    'Source Verification',
    'Citation Generation',
    'PDF / HTML / Markdown Reports',
    'AI-Powered Analysis',
  ];

  return (
    <div className="max-w-4xl mx-auto py-12 px-4 space-y-10">
      {/* Hero Header */}
      <div className="text-center space-y-4">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-accent/10 border border-accent/20 text-accent text-sm font-semibold animate-pulse-slow">
          <Sparkles className="w-4 h-4 text-secondary animate-spin-slow" />
          <span>Intelligent Research & Knowledge Discovery Platform</span>
        </div>
        <h1 className="text-5xl font-extrabold tracking-tight bg-gradient-to-r from-white via-slate-100 to-slate-400 bg-clip-text text-transparent">
          DeepResearch AI
        </h1>
        <p className="text-muted text-lg max-w-xl mx-auto">
          Multi-Agent AI Research Engine for automated web research, source validation, citation generation, and professional report creation.
        </p>
      </div>

      {/* Features Checklist */}
      <div className="flex flex-wrap items-center justify-center gap-6 py-4 border-y border-border/40">
        {features.map((feature, idx) => (
          <div key={idx} className="flex items-center gap-2 text-sm font-bold text-slate-300">
            <CheckCircle2 className="w-4 h-4 text-success shrink-0" />
            <span>{feature}</span>
          </div>
        ))}
      </div>

      {/* Main Form */}
      <form onSubmit={handleSubmit} className="space-y-8 glass rounded-2xl p-8 shadow-2xl relative overflow-hidden border border-border/80">
        {/* Decorative Background Glows */}
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-accent/10 rounded-full blur-3xl -z-10 animate-pulse-slow"></div>
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-secondary/10 rounded-full blur-3xl -z-10 animate-pulse-slow"></div>

        {/* Input Field */}
        <div className="space-y-2">
          <label className="text-sm font-bold text-slate-300 block">Research Topic</label>
          <div className="relative">
            <input
              type="text"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              placeholder="e.g., Quantum Computing Breakthroughs, Artificial Intelligence Ethics..."
              className="w-full bg-[#020617]/75 border border-border rounded-xl py-4 pl-4 pr-12 text-white placeholder-slate-650 focus:outline-none focus:border-accent focus:ring-1 focus:ring-accent transition duration-300 font-semibold text-sm shadow-inner"
              required
            />
            <div className="absolute right-4 top-1/2 -translate-y-1/2 text-muted">
              <Sparkles className="w-5 h-5 animate-pulse text-secondary" />
            </div>
          </div>
        </div>

        {/* Configurations Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {/* Depth Mode Select */}
          <div className="space-y-3">
            <label className="text-sm font-bold text-slate-300 block">Research Depth (Mode)</label>
            <div className="grid grid-cols-3 gap-3">
              {[
                { id: 'fast', label: 'Fast', desc: '1-2 Queries' },
                { id: 'balanced', label: 'Balanced', desc: '3 Queries' },
                { id: 'deep', label: 'Deep', desc: '5 Queries' },
              ].map((m) => (
                <button
                  key={m.id}
                  type="button"
                  onClick={() => setMode(m.id)}
                  className={`flex flex-col items-center justify-center p-3 rounded-xl border transition-all duration-300 cursor-pointer ${
                    mode === m.id
                      ? 'bg-accent/15 border-accent text-white shadow-lg shadow-accent/10'
                      : 'bg-card/40 border-border text-muted hover:border-slate-700 hover:text-slate-200'
                  }`}
                >
                  <span className="font-extrabold text-sm">{m.label}</span>
                  <span className="text-[10px] text-muted/80 mt-1 font-semibold">{m.desc}</span>
                </button>
              ))}
            </div>
          </div>

          {/* Report Mode Select */}
          <div className="space-y-3">
            <label className="text-sm font-bold text-slate-300 block">Report Generation Mode</label>
            <div className="grid grid-cols-3 gap-3">
              {[
                { id: 'template', label: 'Template', desc: 'Fast & Static' },
                { id: 'hybrid', label: 'Hybrid', desc: 'Polish draft' },
                { id: 'llm', label: 'LLM', desc: 'Full Gen' },
              ].map((rm) => (
                <button
                  key={rm.id}
                  type="button"
                  onClick={() => setReportMode(rm.id)}
                  className={`flex flex-col items-center justify-center p-3 rounded-xl border transition-all duration-300 cursor-pointer ${
                    reportMode === rm.id
                      ? 'bg-secondary/15 border-secondary text-white shadow-lg shadow-secondary/10'
                      : 'bg-card/40 border-border text-muted hover:border-slate-700 hover:text-slate-200'
                  }`}
                >
                  <span className="font-extrabold text-sm">{rm.label}</span>
                  <span className="text-[10px] text-muted/80 mt-1 font-semibold">{rm.desc}</span>
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* Output Formats selection */}
        <div className="space-y-3">
          <label className="text-sm font-bold text-slate-300 block">Output Formats</label>
          <div className="flex flex-wrap gap-4">
            {[
              { id: 'pdf', label: 'PDF Report (.pdf)' },
              { id: 'html', label: 'HTML Webpage (.html)' },
              { id: 'markdown', label: 'Markdown Document (.md)' },
            ].map((fmt) => {
              const active = formats.includes(fmt.id);
              return (
                <button
                  key={fmt.id}
                  type="button"
                  onClick={() => handleFormatToggle(fmt.id)}
                  className={`flex items-center gap-2 px-4 py-2.5 rounded-xl border text-sm transition-all duration-300 cursor-pointer ${
                    active
                      ? 'bg-success/10 border-success/30 text-success'
                      : 'bg-card/40 border-border text-muted hover:border-slate-700'
                  }`}
                >
                  <div
                    className={`w-3.5 h-3.5 rounded-sm border flex items-center justify-center ${
                      active ? 'border-success bg-success' : 'border-slate-650'
                    }`}
                  >
                    {active && <span className="text-[9px] text-[#020617] font-bold">✓</span>}
                  </div>
                  <span className="font-bold">{fmt.label}</span>
                </button>
              );
            })}
          </div>
        </div>

        {/* Action Button */}
        <div className="pt-4">
          <button
            type="submit"
            className="w-full py-4 bg-gradient-to-r from-accent via-indigo-650 to-secondary hover:from-blue-500 hover:to-purple-500 text-white rounded-xl font-extrabold transition-all duration-300 shadow-xl shadow-accent/20 hover:shadow-secondary/30 hover:-translate-y-0.5 flex items-center justify-center gap-2 cursor-pointer animate-glow-pulse"
          >
            <Activity className="w-5 h-5 animate-pulse" />
            <span>Generate Research Report</span>
          </button>
        </div>
      </form>
    </div>
  );
};

