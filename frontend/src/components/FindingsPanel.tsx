import React from 'react';
import { BookOpen, ExternalLink, Bookmark } from 'lucide-react';

export interface Finding {
  finding: string;
  source: string;
  citation: string;
  url: string;
}

interface FindingsPanelProps {
  findings: Finding[];
}

export const FindingsPanel: React.FC<FindingsPanelProps> = ({ findings }) => {
  return (
    <div className="glass border border-border rounded-2xl p-6 shadow-xl space-y-6">
      <div className="flex items-center gap-2 border-b border-border/60 pb-4">
        <div className="p-1.5 rounded-lg bg-secondary/15 text-secondary">
          <BookOpen className="w-5 h-5" />
        </div>
        <h2 className="text-xl font-bold text-white">Synthesized Insights</h2>
        <span className="bg-[#020617] border border-border/80 text-muted text-xs px-2.5 py-1 rounded-full font-bold ml-2">
          {(Array.isArray(findings) ? findings.length : 0)} key insights
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {(Array.isArray(findings) ? findings : []).map((item, index) => (
          <div
            key={index}
            className="p-5 bg-card/30 border border-border/80 rounded-xl flex flex-col justify-between hover:border-secondary/60 hover:scale-[1.01] hover:shadow-lg hover:shadow-secondary/5 transition-all duration-300 gap-4 group"
          >
            <div className="space-y-3">
              {/* Finding Title/Row */}
              <div className="flex items-start justify-between gap-4">
                <div className="flex items-center gap-2">
                  <Bookmark className="w-4 h-4 text-secondary shrink-0" />
                  <span className="text-[10px] font-extrabold text-slate-500 uppercase tracking-widest font-mono">
                    Insight #{index + 1}
                  </span>
                </div>
                {item?.url && (
                  <a
                    href={item.url}
                    target="_blank"
                    rel="noreferrer"
                    className="flex items-center gap-1.5 text-[10px] text-accent hover:text-blue-300 hover:underline transition font-bold"
                  >
                    <span className="font-mono bg-accent/10 px-2 py-0.5 rounded border border-accent/20">
                      {item.citation || 'Citation'}
                    </span>
                    <ExternalLink className="w-3 h-3 group-hover:translate-x-0.5 transition-transform" />
                  </a>
                )}
              </div>

              {/* Finding Text */}
              <p className="text-xs leading-relaxed text-slate-300 font-semibold select-text">
                {item?.finding ?? ''}
              </p>
            </div>

            {/* Source Meta info */}
            <div className="border-t border-border/40 pt-3 flex justify-between items-center text-[10px] text-muted">
              <span className="font-bold">Fact Checked Source:</span>
              <span className="text-slate-400 font-extrabold max-w-[200px] truncate" title={item?.source ?? ''}>
                {item?.source ?? ''}
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

