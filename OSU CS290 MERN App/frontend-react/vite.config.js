import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],

  // Include the proxy property for the URL /exercises
  server: {
   proxy: {
     '/exercises': {
       target: 'http://localhost:3000',
       changeOrigin: true
     }
   }
 }
})
