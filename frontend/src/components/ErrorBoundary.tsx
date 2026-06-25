import { Component, type ErrorInfo, type ReactNode } from 'react';
import { ShieldAlert, RefreshCw } from 'lucide-react';

interface Props {
  children: ReactNode;
}

interface State {
  hasError: boolean;
  error: Error | null;
  errorInfo: ErrorInfo | null;
}

export class ErrorBoundary extends Component<Props, State> {
  public state: State = {
    hasError: false,
    error: null,
    errorInfo: null,
  };

  public static getDerivedStateFromError(error: Error): State {
    // Update state so the next render will show the fallback UI.
    return { hasError: true, error, errorInfo: null };
  }

  public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('Uncaught error:', error, errorInfo);
    this.setState({
      error,
      errorInfo,
    });
  }

  private handleReset = () => {
    this.setState({
      hasError: false,
      error: null,
      errorInfo: null,
    });
    window.location.reload();
  };

  private getComponentName(): string {
    const stack = this.state.errorInfo?.componentStack;
    if (!stack) return 'Unknown Component';
    const match = /in\s+([A-Za-z0-9_]+)/.exec(stack);
    return match ? match[1] : 'Unknown Component';
  }

  public render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen bg-[#020617] text-text flex flex-col items-center justify-center p-6 font-sans relative overflow-hidden">
          <div className="max-w-xl w-full glass border border-red-500/20 rounded-2xl p-8 shadow-2xl space-y-6 relative overflow-hidden">
            <div className="absolute -top-32 -right-32 w-64 h-64 bg-red-500/5 rounded-full blur-3xl -z-10"></div>
            
            <div className="flex items-center gap-3 border-b border-border pb-4">
              <div className="p-2.5 rounded-xl bg-red-500/10 text-red-400">
                <ShieldAlert className="w-6 h-6 animate-pulse" />
              </div>
              <div>
                <h1 className="text-xl font-extrabold tracking-tight text-white">Application Exception Caught</h1>
                <span className="text-[10px] font-bold text-red-400/80 tracking-widest uppercase">DeepResearch AI System Shell</span>
              </div>
            </div>

            <div className="space-y-4">
              <p className="text-sm text-slate-400">
                A rendering error occurred in the dashboard user interface. You can view the crash details below or reload the application.
              </p>
              
              <div className="bg-slate-950/60 border border-slate-900 rounded-xl p-4 font-mono text-xs text-red-300 space-y-2 max-h-48 overflow-y-auto">
                <div className="font-bold flex items-center justify-between text-slate-400 border-b border-slate-900 pb-2">
                  <span>Failed Component:</span>
                  <span className="text-white bg-slate-900 px-2 py-0.5 rounded border border-slate-800 font-bold">{this.getComponentName()}</span>
                </div>
                <div className="font-bold pt-2">{this.state.error?.toString()}</div>
                {this.state.errorInfo && (
                  <pre className="text-[10px] leading-relaxed text-slate-500 whitespace-pre-wrap pt-2">
                    {this.state.errorInfo.componentStack}
                  </pre>
                )}
              </div>
            </div>

            <div className="grid grid-cols-2 gap-4">
              <button
                onClick={this.handleReset}
                className="py-3 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white rounded-xl font-bold transition flex items-center justify-center gap-2 cursor-pointer shadow-lg shadow-blue-500/25 text-xs sm:text-sm"
              >
                <RefreshCw className="w-4 h-4" />
                <span>Reload Page</span>
              </button>
              <button
                onClick={() => {
                  window.location.href = window.location.origin + window.location.pathname;
                }}
                className="py-3 bg-slate-900 border border-slate-800 hover:bg-slate-800 text-slate-300 rounded-xl font-bold transition flex items-center justify-center gap-2 cursor-pointer text-xs sm:text-sm"
              >
                <span>Back to Home</span>
              </button>
            </div>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}
