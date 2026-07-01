import { Sandpack } from "@codesandbox/sandpack-react";

type Props = {
  artifact: any;
};

export default function ArtifactPreview({
  artifact,
}: Props) {
  if (!artifact) return null;

  const framework = artifact.content?.framework;
  const previewUrl = artifact.content?.preview_url;

  // ----------------------------
  // React / HTML Preview
  // ----------------------------

  if (previewUrl) {
    return (
      <iframe
        src={previewUrl}
        className="w-full h-full border-0"
        sandbox="allow-scripts allow-same-origin"
      />
    );
  }

  // ----------------------------
  // Android Preview
  // ----------------------------

  if (framework === "android") {
    const code =
      artifact.content?.files?.["MainActivity.kt"] ?? "";

    return (
      <div className="flex h-full items-center justify-center bg-muted/30 p-6">
        <div className="w-[300px] h-[620px] rounded-[2.5rem] border-4 border-foreground/80 bg-black p-3 shadow-xl flex flex-col">

          <div className="mx-auto mb-2 h-1.5 w-16 rounded-full bg-foreground/40" />

          <div className="flex-1 rounded-2xl overflow-hidden">
            {artifact.content?.files?.["preview.html"] ? (
              <iframe
                srcDoc={
                  artifact.content.files["preview.html"]
                }
                className="w-full h-full border-0"
                sandbox="allow-scripts"
              />
            ) : (
              <pre className="overflow-auto h-full whitespace-pre-wrap break-words font-mono text-[9px] text-muted-foreground p-3">
                {code}
              </pre>
            )}
          </div>

        </div>
      </div>
    );
  }

  // ----------------------------
  // Fallback
  // ----------------------------

  return (
    <div className="flex h-full items-center justify-center">
      <div className="rounded-xl border bg-card p-8 text-center max-w-lg">

        <h2 className="text-xl font-semibold mb-2">
          {artifact.title}
        </h2>

        <p className="text-muted-foreground">
          Preview is not available.
        </p>

      </div>
    </div>
  );
}