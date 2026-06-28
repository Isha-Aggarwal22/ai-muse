import { useState } from "react";

export function useArtifacts() {
  const [artifacts, setArtifacts] = useState<any[]>([]);

  const [selectedArtifact, setSelectedArtifact] =
    useState<any>(null);

  const [previewOpen, setPreviewOpen] =
    useState(false);

  const [
    selectedPreviewArtifact,
    setSelectedPreviewArtifact,
  ] = useState<any>(null);

  return {
    artifacts,
    setArtifacts,

    selectedArtifact,
    setSelectedArtifact,

    previewOpen,
    setPreviewOpen,

    selectedPreviewArtifact,
    setSelectedPreviewArtifact,
  };
}