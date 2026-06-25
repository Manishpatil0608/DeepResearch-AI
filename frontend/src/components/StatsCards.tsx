import React, { useState, useEffect } from 'react';
import { Clock, Search, BookOpen, Quote } from 'lucide-react';

interface StatsCardsProps {
  runtime: number;
  sourcesCount: number;
  findingsCount: number;
  citationsCount: number;
}

const AnimatedCounter: React.FC<{ value: number; decimals?: number; suffix?: string }> = ({
  value,
  decimals = 0,
  suffix = '',
}) => {
  const [count, setCount] = useState(0);

  useEffect(() => {
    if (value <= 0) {
      setCount(0);
      return;
    }
    const duration = 800; // ms
    const frameRate = 1000 / 60; // 60fps
    const totalFrames = Math.round(duration / frameRate);
    let frame = 0;

    const timer = setInterval(() => {
      frame++;
      const progress = frame / totalFrames;
      const easeOutQuad = progress * (2 - progress); // ease out quad curve
      setCount(easeOutQuad * value);

      if (frame >= totalFrames) {
        setCount(value);
        clearInterval(timer);
      }
    }, frameRate);

    return () => clearInterval(timer);
  }, [value]);

  return (
    <span>
      {count.toFixed(decimals)}
      {suffix}
    </span>
  );
};

export const StatsCards: React.FC<StatsCardsProps> = ({
  runtime,
  sourcesCount,
  findingsCount,
  citationsCount,
}) => {
  const stats = [
    {
      label: 'Research Runtime',
      value: runtime,
      decimals: 2,
      suffix: 's',
      icon: Clock,
      color: 'from-accent to-indigo-500',
      bgGlow: 'bg-accent/10',
      border: 'border-accent/30 hover:border-accent/60',
      text: 'text-accent',
    },
    {
      label: 'Sources Analyzed',
      value: sourcesCount,
      decimals: 0,
      suffix: '',
      icon: Search,
      color: 'from-cyan-500 to-accent',
      bgGlow: 'bg-cyan-500/10',
      border: 'border-cyan-500/30 hover:border-cyan-500/60',
      text: 'text-cyan-400',
    },
    {
      label: 'Insights Extracted',
      value: findingsCount,
      decimals: 0,
      suffix: '',
      icon: BookOpen,
      color: 'from-secondary to-pink-500',
      bgGlow: 'bg-secondary/10',
      border: 'border-secondary/30 hover:border-secondary/60',
      text: 'text-secondary',
    },
    {
      label: 'Citations Formatted',
      value: citationsCount,
      decimals: 0,
      suffix: '',
      icon: Quote,
      color: 'from-success to-teal-500',
      bgGlow: 'bg-success/10',
      border: 'border-success/30 hover:border-success/60',
      text: 'text-success',
    },
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 max-w-6xl mx-auto px-4">
      {stats.map((stat, index) => {
        const Icon = stat.icon;
        return (
          <div
            key={index}
            className={`p-6 rounded-2xl glass border ${stat.border} relative overflow-hidden flex items-center justify-between transition-all duration-300 hover:scale-[1.03] shadow-lg`}
          >
            {/* Background Glow */}
            <div className={`absolute -right-10 -bottom-10 w-24 h-24 ${stat.bgGlow} rounded-full blur-2xl -z-10`}></div>

            <div className="space-y-1">
              <span className="text-[10px] font-extrabold text-muted uppercase tracking-widest block">{stat.label}</span>
              <span className="text-3xl font-extrabold text-white tracking-tight block">
                <AnimatedCounter value={stat.value} decimals={stat.decimals} suffix={stat.suffix} />
              </span>
            </div>

            <div className={`p-3 rounded-xl bg-gradient-to-br ${stat.color} text-white shadow-lg`}>
              <Icon className="w-5 h-5" />
            </div>
          </div>
        );
      })}
    </div>
  );
};

