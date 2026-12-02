/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0fdf4',
          100: '#dcfce7',
          500: '#22c55e',
          600: '#16a34a',
          700: '#15803d',
        },
        elderly: {
          dark: '#0f172a',
          card: '#ffffff',
          accent: '#2563eb',
          warning: '#ea580c',
          danger: '#dc2626',
        }
      },
      fontSize: {
        'elderly-base': '1.25rem', // 20px base for easy reading
        'elderly-lg': '1.5rem',   // 24px
        'elderly-xl': '1.875rem', // 30px
      }
    },
  },
  plugins: [],
};
