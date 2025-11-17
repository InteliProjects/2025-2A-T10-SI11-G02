import { defineConfig } from "vite";
import react from "@vitejs/plugin-react-swc";
import path from "path";
import { componentTagger } from "lovable-tagger";

// https://vitejs.dev/config/
export default defineConfig(({ mode }) => ({
  server: {
    host: "::",
    port: 8080,
    // Configurações para uploads grandes
    cors: true,
    proxy: {
      '/async-batch': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        timeout: 900000, // 15 minutos
        proxyTimeout: 900000, // 15 minutos
      }
    }
  },
  plugins: [
    react(),
    mode === 'development' &&
    componentTagger(),
  ].filter(Boolean),
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "./src"),
    },
  },
}));
