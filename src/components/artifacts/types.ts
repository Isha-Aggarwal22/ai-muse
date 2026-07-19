export type PreviewArtifact = {
  title?: string;
  type?: string;
  content?: {
    framework?: string;
    files?: Record<string, string>;
  };
};
