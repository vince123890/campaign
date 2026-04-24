/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        brand: {
          beige: '#f5ede0',
          cream: '#ede4d3',
          green: '#2d4a3e',
          'green-light': '#3d5543',
          brown: '#8b6f47',
          dark: '#2a2520',
        },
      },
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        display: ['Fraunces', 'Georgia', 'serif'],
      },
      boxShadow: {
        card: '0 1px 2px rgba(42,37,32,0.05), 0 6px 24px -8px rgba(42,37,32,0.12)',
      },
    },
  },
  plugins: [],
}
