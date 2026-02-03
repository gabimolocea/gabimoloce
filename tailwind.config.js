/** @type {import('tailwindcss').Config} */
export default {
  content: [
    './templates/**/*.html',
    './core/templates/**/*.html',
    './work/templates/**/*.html',
    './blog/templates/**/*.html',
    './frontend/**/*.js',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#2563eb',
        secondary: '#64748b',
      },
    },
  },
  plugins: [],
}
