import React, { useState, useRef } from 'react';
import { Eye, FileText, Share2, ArrowUp } from 'lucide-react';

interface ReportViewerProps {
  topic: string;
  reportContent: string;
}

export const ReportViewer: React.FC<ReportViewerProps> = ({ topic, reportContent }) => {
  const [scrollProgress, setScrollProgress] = useState(0);
  const [copied, setCopied] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  const handleScroll = () => {
    const container = containerRef.current;
    if (!container) return;
    const totalHeight = container.scrollHeight - container.clientHeight;
    if (totalHeight <= 0) {
      setScrollProgress(0);
      return;
    }
    const progress = (container.scrollTop / totalHeight) * 100;
    setScrollProgress(progress);
  };

  const handleCopy = () => {
    navigator.clipboard.writeText(reportContent);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleScrollTop = () => {
    const container = containerRef.current;
    if (container) {
      container.scrollTo({ top: 0, behavior: 'smooth' });
    }
  };

  return (
    <div className="glass border border-border rounded-2xl p-6 shadow-xl space-y-4 overflow-hidden relative">
      {/* Sticky Top Header & Toolbar */}
      <div className="flex justify-between items-center border-b border-border/60 pb-4">
        <div className="flex items-center gap-2">
          <div className="p-1.5 rounded-lg bg-accent/15 text-accent animate-pulse-slow">
            <Eye className="w-5 h-5" />
          </div>
          <div>
            <h2 className="text-xl font-bold text-white">Report Previewer</h2>
            <p className="text-[10px] text-muted font-bold font-mono">AUTONOMOUSLY COMPILED DOCUMENT</p>
          </div>
        </div>
        
        {/* Sticky Toolbar Actions */}
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={handleCopy}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-card border border-border text-xs font-bold text-text hover:bg-slate-800 hover:text-white transition cursor-pointer"
          >
            <Share2 className="w-3.5 h-3.5" />
            <span>{copied ? 'Copied!' : 'Copy Report'}</span>
          </button>
          <button
            type="button"
            onClick={handleScrollTop}
            className="p-1.5 rounded-xl bg-card border border-border text-muted hover:text-white transition cursor-pointer"
            title="Scroll to top"
          >
            <ArrowUp className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Scroll Progress Bar */}
      <div className="w-full bg-[#020617] h-1 rounded-full overflow-hidden border border-border/40">
        <div
          className="bg-gradient-to-r from-accent via-indigo-500 to-secondary h-full rounded-full transition-all duration-100 ease-out"
          style={{ width: `${scrollProgress}%` }}
        ></div>
      </div>

      {/* Styled Markdown Viewer Container */}
      <div
        ref={containerRef}
        onScroll={handleScroll}
        className="bg-[#020617]/50 border border-border rounded-xl p-6 md:p-8 max-h-[500px] overflow-y-auto font-sans leading-relaxed text-slate-300 space-y-6 scrollbar-thin select-text"
      >
        <div className="border-b border-border pb-4">
          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight">
            Research Report: {topic}
          </h1>
          <div className="text-[10px] text-muted font-mono mt-2 flex items-center gap-1.5">
            <FileText className="w-3.5 h-3.5 text-accent" />
            <span>Compiled by DeepResearch AI • Intelligent Knowledge Discovery Engine</span>
          </div>
        </div>

        {/* Section Contents Parser (Simple Markdown simulation) */}
        {(reportContent ?? '').split('## ').map((section, idx) => {
          if (!section || !section.trim()) return null;
          const lines = section.split('\n');
          const title = (lines[0] ?? '').trim();
          const body = lines.slice(1).join('\n').trim();

          return (
            <div key={idx} className="space-y-3">
              <h2 className="text-base font-extrabold text-white border-l-2 border-accent pl-3 tracking-wide">
                {title}
              </h2>
              <div className="text-xs leading-relaxed text-slate-350 whitespace-pre-wrap pl-4 font-semibold">
                {(body ?? '').split('\n\n').map((para, pIdx) => {
                  if (!para) return null;
                  if (para.trim().startsWith('* ')) {
                    return (
                      <ul key={pIdx} className="list-disc pl-4 space-y-1.5 text-slate-400 font-semibold my-2">
                        {(para ?? '').split('\n').map((li, lIdx) => (
                          <li key={lIdx}>{(li ?? '').replace('* ', '')}</li>
                        ))}
                      </ul>
                    );
                  }
                  return (
                    <p key={pIdx} className="leading-relaxed font-semibold mb-3">
                      {para}
                    </p>
                  );
                })}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

