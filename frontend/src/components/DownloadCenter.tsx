import React from 'react';
import { Download, FileText, Globe, Code, CheckCircle2 } from 'lucide-react';

interface DownloadCenterProps {
  formats: string[];
  topic: string;
  jobId: string | null;
}

export const DownloadCenter: React.FC<DownloadCenterProps> = ({ formats, topic, jobId }) => {
  const getFormatLabel = (fmt: string) => {
    if (fmt === 'pdf') {
      return {
        label: 'PDF Document',
        ext: '.pdf',
        icon: FileText,
        color: 'hover:border-red-500/30 hover:bg-red-500/5 text-red-400 border-border/80 bg-card/20',
        badge: 'bg-red-500/10 text-red-400 border-red-500/20',
      };
    }
    if (fmt === 'html') {
      return {
        label: 'HTML Webpage',
        ext: '.html',
        icon: Globe,
        color: 'hover:border-success/30 hover:bg-success/5 text-success border-border/80 bg-card/20',
        badge: 'bg-success/10 text-success border-success/20',
      };
    }
    return {
      label: 'Markdown File',
      ext: '.md',
      icon: Code,
      color: 'hover:border-accent/30 hover:bg-accent/5 text-accent border-border/80 bg-card/20',
      badge: 'bg-accent/10 text-accent border-accent/20',
    };
  };

  const handleDownload = (fmt: string) => {
    if (!jobId) {
      alert('Error: No research job ID associated with this report.');
      return;
    }
    const downloadUrl = `http://localhost:8000/api/download/${jobId}/${fmt}`;
    window.open(downloadUrl, '_blank');
  };

  return (
    <div className="glass border border-border rounded-2xl p-6 shadow-xl space-y-6">
      <div className="flex items-center gap-2 border-b border-border/60 pb-4">
        <div className="p-1.5 rounded-lg bg-success/15 text-success">
          <Download className="w-5 h-5" />
        </div>
        <h2 className="text-xl font-bold text-white">Download Center</h2>
        <span className="text-xs text-muted font-bold font-mono">EXPORT ASSETS READY</span>
      </div>
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        {(Array.isArray(formats) ? formats : []).map((fmt) => {
          if (!fmt) return null;
          const cfg = getFormatLabel(fmt);
          const Icon = cfg.icon;

          return (
            <button
              key={fmt}
              type="button"
              onClick={() => handleDownload(fmt)}
              className={`p-5 rounded-xl border flex flex-col items-center justify-between text-center gap-4 transition-all duration-300 hover:scale-[1.03] group shadow-md cursor-pointer ${cfg.color}`}
            >
              <div className="w-full flex justify-between items-center text-[9px] font-extrabold uppercase tracking-wider">
                <span className={`px-2 py-0.5 rounded border ${cfg.badge}`}>Ready</span>
                <CheckCircle2 className="w-4 h-4 text-success" />
              </div>

              <div className="p-3.5 bg-[#020617] border border-border rounded-2xl group-hover:scale-110 transition duration-300">
                <Icon className="w-8 h-8" />
              </div>
              <div className="space-y-1 w-full">
                <div className="font-extrabold text-sm text-white group-hover:text-inherit transition">{cfg.label}</div>
                <div className="text-[9px] font-bold text-muted truncate max-w-full px-2" title={(topic ?? '').replace(/\s+/g, '_').toLowerCase() + cfg.ext}>
                  {(topic ?? '').replace(/\s+/g, '_').toLowerCase()}
                  {cfg.ext}
                </div>
              </div>
              <div className="w-full py-2 bg-[#020617] border border-border rounded-lg text-xs font-extrabold transition group-hover:bg-[#020617]/40 text-white">
                Download File
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
};

