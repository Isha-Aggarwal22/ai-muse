export type ModelId = "openai" | "gemini" | "claude";

export interface ModelMeta {
  id: ModelId;
  name: string;
  tagline: string;
  accent: string;
  ring: string;
  dot: string;
  glyph: string;
}