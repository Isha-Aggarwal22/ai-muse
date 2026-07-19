import type { ModelId, ModelMeta } from "@/types/model";

export const MODELS: Record<ModelId, ModelMeta> = {
    openai: {
      id: "openai",
      name: "OpenAI",
      tagline: "GPT-style reasoning, broad knowledge, and creative output.",
      accent: "bg-emerald-500/15 text-emerald-600 dark:text-emerald-400 border-emerald-500/30",
      ring: "ring-emerald-500/40",
      dot: "bg-emerald-500",
      glyph: "GPT",
    },
    gemini: {
      id: "gemini",
      name: "Gemini",
      tagline: "Google's multimodal model for fast, grounded responses.",
      accent: "bg-sky-500/15 text-sky-600 dark:text-sky-400 border-sky-500/30",
      ring: "ring-sky-500/40",
      dot: "bg-sky-500",
      glyph: "GEM",
    },
    claude: {
      id: "claude",
      name: "Claude",
      tagline: "Anthropic's thoughtful assistant with a calm, careful tone.",
      accent: "bg-orange-500/15 text-orange-600 dark:text-orange-400 border-orange-500/30",
      ring: "ring-orange-500/40",
      dot: "bg-orange-500",
      glyph: "CLA",
    },
  };