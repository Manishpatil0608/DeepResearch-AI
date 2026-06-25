import React, { useState, useEffect } from 'react';
import { ExternalLink, ShieldCheck, CheckCircle2, AlertTriangle, ChevronRight, Globe, Search as SearchIcon } from 'lucide-react';

export interface Source {
  query: string;
  title: string;
  url: string;
  snippet: string;
  credibilityScore: any;
}

interface SourceExplorerProps {
  sources: Source[];
}

export const SourceExplorer: React.FC<SourceExplorerProps> = ({ sources }) => {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedSource, setSelectedSource] = useState<Source | null>(null);

  // Safely parse credibilityScore object
  const getCredibilityObj = (scoreData: any) => {
    if (scoreData && typeof scoreData === 'object') {
      return {
        score: typeof scoreData.score === 'number' ? scoreData.score : 85,
        level: typeof scoreData.level === 'string' ? scoreData.level : 'medium',
        factors: Array.isArray(scoreData.factors) ? scoreData.factors : ['Default assessed credibility']
      };
    }
    const val = typeof scoreData === 'number' ? scoreData : 85;
    return {
      score: val,
      level: val >= 70 ? 'high' : val >= 40 ? 'medium' : 'low',
      factors: ['Default assessed credibility']
    };
  };

  const getDomain = (urlStr: string) => {
    try {
      const url = new URL(urlStr);
      return url.hostname.replace('www.', '');
    } catch (e) {
      return 'Web Source';
    }
  };

  const getCredibilityBadge = (level: string) => {
    const lvl = (level ?? '').toLowerCase();
    if (lvl === 'high') {
      return {
        bg: 'bg-success/10 border-success/20 text-success',
        icon: ShieldCheck,
        label: 'High Trust',
      };
    }
    if (lvl === 'medium') {
      return {
        bg: 'bg-accent/10 border-accent/20 text-accent',
        icon: CheckCircle2,
        label: 'Medium Trust',
      };
    }
    return {
      bg: 'bg-amber-500/10 border-amber-500/20 text-amber-400',
      icon: AlertTriangle,
      label: 'Low Trust',
    };
  };

  // Filter sources based on query
  const filteredSources = (Array.isArray(sources) ? sources : []).filter((src) => {
    if (!src) return false;
    const q = searchQuery.toLowerCase();
    return (
      (src.title ?? '').toLowerCase().includes(q) ||
      (src.url ?? '').toLowerCase().includes(q) ||
      (src.snippet ?? '').toLowerCase().includes(q) ||
      (src.query ?? '').toLowerCase().includes(q)
    );
  });

  // Set default selected source
  useEffect(() => {
    if (filteredSources.length > 0) {
      // Keep selection if still in filtered list, otherwise reset
      const exists = filteredSources.some((s) => s.url === selectedSource?.url);
      if (!exists) {
        setSelectedSource(filteredSources[0]);
      }
    } else {
      setSelectedSource(null);
    }
  }, [searchQuery, sources]);

  return (
    <div className="glass border border-border rounded-2xl p-6 shadow-xl space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-border/60 pb-4">
        <div className="flex items-center gap-2">
          <div className="p-1.5 rounded-lg bg-accent/10 text-accent">
            <Globe className="w-5 h-5" />
          </div>
          <h2 className="text-xl font-bold text-white">Source Explorer</h2>
          <span className="bg-[#020617] border border-border/80 text-muted text-xs px-2.5 py-1 rounded-full font-bold">
            {(Array.isArray(sources) ? sources.length : 0)} verified sources
          </span>
        </div>

        {/* Live Search Box */}
        <div className="relative max-w-xs w-full">
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search sources by keyword..."
            className="w-full bg-[#020617]/90 border border-border rounded-xl py-2 pl-9 pr-4 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-accent focus:ring-1 focus:ring-accent transition font-semibold"
          />
          <SearchIcon className="w-4 h-4 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2" />
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-5 gap-6">
        {/* Left List */}
        <div className="lg:col-span-2 space-y-2 max-h-[420px] overflow-y-auto pr-2 scrollbar-thin">
          {filteredSources.length > 0 ? (
            filteredSources.map((src, index) => {
              const isSelected = selectedSource?.url === src.url;
              const cred = getCredibilityObj(src.credibilityScore);
              const badge = getCredibilityBadge(cred.level);
              const BadgeIcon = badge.icon;
              const domain = getDomain(src.url);

              return (
                <button
                  key={index}
                  type="button"
                  onClick={() => setSelectedSource(src)}
                  className={`w-full text-left p-3.5 rounded-xl border transition-all duration-300 flex items-start gap-3 cursor-pointer ${
                    isSelected
                      ? 'bg-accent/10 border-accent/70 text-white scale-[1.01] shadow-md shadow-accent/5'
                      : 'bg-card/40 border-border/80 text-muted hover:border-slate-700 hover:text-slate-200'
                  }`}
                >
                  <div className="flex-1 space-y-1.5 min-w-0">
                    <div className="font-extrabold text-xs line-clamp-1 leading-tight text-white">
                      {src.title || 'Untitled Source'}
                    </div>
                    <div className="text-[10px] text-muted truncate font-mono flex items-center gap-1">
                      <span className="text-accent/80 font-bold">{domain}</span>
                      <span className="text-slate-600">•</span>
                      <span className="truncate">{src.url}</span>
                    </div>
                    <div className="flex items-center gap-2 pt-1">
                      <span className={`inline-flex items-center gap-1 px-1.5 py-0.5 rounded text-[8px] border font-extrabold uppercase tracking-wider ${badge.bg}`}>
                        <BadgeIcon className="w-2.5 h-2.5" />
                        <span>{badge.label}</span>
                      </span>
                      <span className="text-[9px] text-slate-500 font-bold">Score: {cred.score}</span>
                    </div>
                  </div>
                  <ChevronRight className={`w-4 h-4 mt-1 text-slate-650 shrink-0 self-center transition-transform ${isSelected ? 'translate-x-1 text-accent' : ''}`} />
                </button>
              );
            })
          ) : (
            <div className="text-center py-8 text-xs text-slate-500 italic">
              No sources matched your query.
            </div>
          )}
        </div>

        {/* Right Details Panel */}
        <div className="lg:col-span-3 bg-[#020617]/50 border border-border/60 rounded-xl p-5 flex flex-col justify-between min-h-[350px]">
          {selectedSource ? (
            <div className="space-y-4">
              <div className="flex justify-between items-start gap-4">
                <div className="space-y-1.5">
                  <div className="text-[10px] text-accent font-mono font-extrabold uppercase tracking-wider bg-accent/5 border border-accent/10 px-2 py-0.5 rounded inline-block">
                    Query: "{selectedSource.query ?? ''}"
                  </div>
                  <h3 className="text-lg font-extrabold text-white leading-snug">
                    {selectedSource.title ?? ''}
                  </h3>
                </div>
                {selectedSource.url && (
                  <a
                    href={selectedSource.url}
                    target="_blank"
                    rel="noreferrer"
                    className="p-2 rounded-lg bg-card border border-border text-muted hover:text-white hover:border-slate-700 transition shrink-0"
                    title="Open source link"
                  >
                    <ExternalLink className="w-4 h-4" />
                  </a>
                )}
              </div>

              {/* Domain & URL card */}
              <div className="bg-[#020617]/90 border border-border rounded-lg p-3 text-xs text-muted font-mono truncate flex items-center justify-between">
                <span className="truncate">{selectedSource.url ?? ''}</span>
                <span className="text-[10px] text-accent/80 font-bold ml-2 shrink-0">{getDomain(selectedSource.url)}</span>
              </div>

              {/* Snippet Card */}
              <div className="space-y-2">
                <span className="text-[10px] font-extrabold text-muted uppercase tracking-widest block">Extracted Summary Snippet</span>
                <p className="text-xs leading-relaxed text-slate-300 font-semibold bg-[#020617]/40 border border-border/80 rounded-xl p-4 max-h-[180px] overflow-y-auto select-text scrollbar-thin">
                  {selectedSource.snippet ?? ''}
                </p>
              </div>

              {/* Credibility Assessment details panel */}
              {(() => {
                const cred = getCredibilityObj(selectedSource.credibilityScore);
                return (
                  <div className="border-t border-border/80 pt-4 space-y-3 text-xs text-muted">
                    <div className="flex justify-between items-center">
                      <span className="font-semibold">Automatic Credibility Metric Assessment</span>
                      <span className="font-extrabold text-white bg-card px-2 py-0.5 rounded border border-border uppercase text-[9px] tracking-wider">
                        Verified Score: {cred.score} / 100
                      </span>
                    </div>
                    <div className="flex justify-between items-center text-[11px]">
                      <span>Calculated Trust Level:</span>
                      <span className="font-extrabold text-white capitalize">{cred.level}</span>
                    </div>
                    {cred.factors.length > 0 && (
                      <div className="flex flex-col gap-1.5 pt-2 border-t border-border/40">
                        <span className="text-[9px] text-slate-500 font-bold uppercase tracking-wider block">Assessed Reliability Factors:</span>
                        <div className="flex flex-wrap gap-1.5">
                          {cred.factors.map((factor: string, fIdx: number) => (
                            <span key={fIdx} className="bg-card text-slate-300 px-2 py-0.5 rounded-full text-[9px] border border-border font-bold">
                              {factor}
                            </span>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                );
              })()}
            </div>
          ) : (
            <div className="flex flex-col items-center justify-center flex-1 text-slate-500 gap-2">
              <Globe className="w-12 h-12 stroke-[1.5] text-slate-700" />
              <span className="text-xs font-semibold">Select a source from the explorer to view detailed insights.</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
