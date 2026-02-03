import { defineConfig } from 'vite';
import { resolve } from 'path';

export default defineConfig({
  base: '/static/',
  build: {
    manifest: true,
    outDir: resolve('./static/dist'),
    rollupOptions: {
      input: {
        main: resolve('./frontend/main.js'),
      },
    },
    cssCodeSplit: false, // Bundle all CSS into one file
  },
  server: {
    host: 'localhost',
    port: 5173,
    open: false,
    cors: true,
    strictPort: true,
  },
});
