function injectNavigationBlock(html: string) {
  const blockScript = `
    <script>
      document.addEventListener('click', function(e) {
        const link = e.target.closest('a, button');
        if (!link) return;
        e.preventDefault();
        e.stopPropagation();
        e.stopImmediatePropagation();
        const href = link.getAttribute('href') || '';
        if (href.startsWith('#')) {
          const target = document.getElementById(href.slice(1));
          if (target) target.scrollIntoView({ behavior: 'smooth' });
        }
      }, true);
    </script>
  `;
  return html.includes("</body>") ? html.replace("</body>", blockScript + "</body>") : html + blockScript;
}

type Props = {
  artifact: any;
};

export default function ArtifactPreview({
  artifact,
}: Props) {

  if (!artifact) return null;

  const isAndroid =
    artifact.content?.framework === "android";

  const isIos =
    artifact.content?.framework === "ios";

    const isHtml =
    artifact.content?.framework === "html";  

    const isReact =
    artifact.content?.framework === "react";

  if (isAndroid) {

    const code =
      artifact.content?.files?.["MainActivity.kt"] ?? "";

    return (
      <div className="flex h-full items-center justify-center bg-muted/30 p-6">

        <div className="w-[300px] h-[620px] rounded-[2.5rem] border-4 border-foreground/80 bg-black p-3 shadow-xl flex flex-col">

        <div className="mx-auto mb-2 h-1.5 w-16 rounded-full bg-foreground/40" />

        <div className="flex-1 rounded-2xl overflow-hidden" style={{scrollbarWidth: 'none'}}>

  {artifact.content?.files?.["preview.html"] ? (
    <iframe
      srcDoc={injectNavigationBlock(artifact.content.files["preview.html"])}
      className="w-full h-full border-0"
                style={{scrollbarWidth: 'none', overflow: 'hidden'}}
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
                srcDoc={injectNavigationBlock(artifact.content.files["preview.html"])}
                className="w-full h-full border-0"
                style={{scrollbarWidth: 'none'}}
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
          srcDoc={injectNavigationBlock(artifact.content?.files?.["index.html"] ?? "")}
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
          srcDoc={injectNavigationBlock(artifact.content?.files?.["preview.html"] ?? "")}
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