type Props = {
  artifact: any;
};

export default function ArtifactPreview({
  artifact,
}: Props) {

  if (!artifact) return null;

  return (
    <div className="flex h-full items-center justify-center">

      <div className="rounded-xl border bg-card p-8 text-center max-w-lg">

        <h2 className="text-xl font-semibold mb-2">
          {artifact.title}
        </h2>

        <p className="text-muted-foreground mb-6">
          Live Preview Engine is coming next.
        </p>

        <div className="rounded-lg bg-muted p-4 text-sm text-left">

          <p>
            <strong>Type:</strong> {artifact.type}
          </p>

          <p>
            <strong>Files:</strong>{" "}
            {Object.keys(
              artifact.content?.files ?? {}
            ).length}
          </p>

        </div>

      </div>

    </div>
  );
}