type ArtifactPanelProps = {
  artifacts: any[]
  selectedArtifact: any
  setSelectedArtifact: any
  setPreviewOpen: any
}
export default function ArtifactPanel({
  artifacts,
  selectedArtifact,
  setSelectedArtifact,
  setPreviewOpen,
}: ArtifactPanelProps) {
    return (
      <div className="border-t border-sidebar-border mt-2 pt-2">
  
        <p className="px-2 py-1 text-xs font-medium uppercase tracking-wider text-sidebar-foreground/50">
          Artifacts
        </p>
  
        <div className="flex flex-col gap-1">
  
          {artifacts.map((artifact) => (
  
            <button
              key={artifact.id}
              onClick={() => {
                setSelectedArtifact(artifact);
                setPreviewOpen(true);
              }}
              className="rounded-lg px-3 py-2 text-left text-sm hover:bg-sidebar-accent/60"
            >
              {artifact.title}
            </button>
  
          ))}
  
        </div>
  
      </div>
    )
  }