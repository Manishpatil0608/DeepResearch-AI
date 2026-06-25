/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: '#020617',
        card: '#0F172A',
        border: '#1E293B',
        accent: '#3B82F6',
        secondary: '#8B5CF6',
        success: '#22C55E',
        text: '#F8FAFC',
        muted: '#94A3B8',
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'spin-slow': 'spin 8s linear infinite',
        'glow-pulse': 'glow 2s cubic-bezier(0.4, 0, 0.6, 1) infinite',
      },
      keyframes: {
        glow: {
          '0%, 100%': { opacity: '0.8', filter: 'drop-shadow(0 0 10px rgba(59, 130, 246, 0.4))' },
          '50%': { opacity: '1', filter: 'drop-shadow(0 0 20px rgba(139, 92, 246, 0.6))' },
        }
      }
    },
  },
  plugins: [],
}

