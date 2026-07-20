import { defineConfig } from "@lovable.dev/vite-tanstack-config";

export default defineConfig({
  // 👇 ADD THIS
  nitro: process.env.VERCEL ? true : false,

  tanstackStart: {
    server: {
      entry: "server",
    },
  },

  vite: {
    server: {
      watch: {
        ignored: [
          "**/backend/temp_projects/**"
        ]
      }
    }
  }
});