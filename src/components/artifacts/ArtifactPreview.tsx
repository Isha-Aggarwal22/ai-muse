import type { PreviewArtifact } from "./types";

function preparePreviewDocument(html: string) {
  const source = html?.trim() ?? "";
  // Old artifacts may pre-date the backend preview contract. Never render their
  // raw model output as a page.
  if (!/<(?:html|body|main|section|div)\b/i.test(source)) {
    return `<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;display:grid;min-height:100vh;place-items:center;background:radial-gradient(circle at top,#312e81,#090b17 60%);color:#f8fafc;font:16px system-ui}.card{max-width:420px;padding:32px;border:1px solid #ffffff24;border-radius:24px;background:#ffffff10;box-shadow:0 24px 64px #0006}h1{margin-top:0}</style></head><body><main class="card"><h1>Preview is being prepared</h1><p>This artifact did not include a renderable preview. Generate it again to receive the full interactive experience.</p></main></body></html>`;
  }
  const blockScript = `
    <script>
      document.addEventListener('click', function(e) {
        const link = e.target.closest('a');
        if (!link) return;
        const href = link.getAttribute('href') || '';
        if (href.startsWith('#')) {
          const target = document.getElementById(href.slice(1));
          if (target) target.scrollIntoView({ behavior: 'smooth' });
          return;
        }
        if (href && href !== 'javascript:void(0)') {
          e.preventDefault();
        }
      }, true);
    </script>
  `;
  return source.includes("</body>")
    ? source.replace("</body>", blockScript + "</body>")
    : source + blockScript;
}

type Props = {
  artifact: PreviewArtifact | null;
};

export default function ArtifactPreview({ artifact }: Props) {
  if (!artifact) return null;

  const isAndroid = artifact.content?.framework === "android";

  const isIos = artifact.content?.framework === "ios";

  const isHtml = artifact.content?.framework === "html";

  const isReact = artifact.content?.framework === "react";

  if (isAndroid) {
    const code = artifact.content?.files?.["MainActivity.kt"] ?? "";

    return (
      <div className="flex h-full items-center justify-center bg-muted/30 p-6">
        <div className="w-[300px] h-[620px] rounded-[2.5rem] border-4 border-foreground/80 bg-black p-3 shadow-xl flex flex-col">
          <div className="mx-auto mb-2 h-1.5 w-16 rounded-full bg-foreground/40" />

          <div className="flex-1 rounded-2xl overflow-hidden" style={{ scrollbarWidth: "none" }}>
            {artifact.content?.files?.["preview.html"] ? (
              <iframe
                srcDoc={preparePreviewDocument(artifact.content.files["preview.html"])}
                className="w-full h-full border-0"
                style={{ scrollbarWidth: "none", overflow: "hidden" }}
                sandbox="allow-scripts allow-same-origin"
                scrolling="auto"
              />
            ) : (
              <pre className="overflow-y-auto h-full whitespace-pre-wrap break-words font-mono text-[9px] text-muted-foreground p-3">
                {code.slice(0, 1500)}
                {code.length > 1500 ? "\n..." : ""}
              </pre>
            )}
          </div>
        </div>
      </div>
    );
  }

  if (isIos) {
    return (
      <div className="flex h-full items-center justify-center bg-muted/30 p-6">
        <div className="w-[300px] h-[620px] rounded-[3rem] border-[6px] border-foreground/90 bg-black p-2 shadow-xl flex flex-col">
          <div className="mx-auto mt-1 mb-2 h-6 w-24 rounded-full bg-foreground/90" />
          <div className="flex-1 rounded-[2rem] overflow-hidden">
            {artifact.content?.files?.["preview.html"] ? (
              <iframe
                srcDoc={preparePreviewDocument(artifact.content.files["preview.html"])}
                className="w-full h-full border-0"
                style={{ scrollbarWidth: "none" }}
                sandbox="allow-scripts"
              />
            ) : (
              <pre className="overflow-y-auto h-full whitespace-pre-wrap break-words font-mono text-[9px] text-muted-foreground p-3">
                {artifact.content?.files?.["ContentView.swift"]?.slice(0, 1500)}
              </pre>
            )}
          </div>
        </div>
      </div>
    );
  }

  if (isHtml) {
    return (
      <div className="h-full w-full">
        <iframe
          srcDoc={preparePreviewDocument(artifact.content?.files?.["index.html"] ?? "")}
          className="w-full h-full border-0"
          sandbox="allow-scripts allow-same-origin"
          title="HTML Preview"
        />
      </div>
    );
  }

  if (isReact) {
    return (
      <div className="h-full w-full">
        <iframe
          srcDoc={preparePreviewDocument(artifact.content?.files?.["preview.html"] ?? "")}
          className="w-full h-full border-0"
          sandbox="allow-scripts allow-same-origin"
          title="React Preview"
        />
      </div>
    );
  }

  return (
    <div className="flex h-full items-center justify-center">
      <div className="rounded-xl border bg-card p-8 text-center max-w-lg">
        <h2 className="text-xl font-semibold mb-2">{artifact.title}</h2>

        <p className="text-muted-foreground mb-6">Live Preview Engine is coming next.</p>

        <div className="rounded-lg bg-muted p-4 text-sm text-left">
          <p>
            <strong>Type:</strong> {artifact.type}
          </p>

          <p>
            <strong>Files:</strong> {Object.keys(artifact.content?.files ?? {}).length}
          </p>
        </div>
      </div>
    </div>
  );
}
