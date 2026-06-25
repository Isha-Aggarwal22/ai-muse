import { ApiArtifact } from "../artifacts/ApiArtifacts";

export function FormattedContent({
  content,
}: {
  content?: any;
}) {
  if (!content) {
    return null;
  }

  let parsedContent = content;

  // Convert JSON string from DB into object
  if (typeof content === "string") {
    try {
      parsedContent = JSON.parse(content);
    } catch {
      parsedContent = content;
    }
  }

  // API Artifact Renderer
  if (
    typeof parsedContent === "object" &&
    parsedContent?.type === "api_design"
  ) {
    return (
      <ApiArtifact
        artifact={parsedContent}
      />
    );
  }

  // Normal Chat / Code Block Rendering
  const textContent =
    typeof parsedContent === "string"
      ? parsedContent
      : JSON.stringify(parsedContent, null, 2);

  const blocks = textContent.split(/```/);

  return (
    <div className="space-y-2">
      {blocks.map((block: string, i: number) => {
        if (i % 2 === 1) {
          const firstNewline = block.indexOf("\n");

          const code =
            firstNewline >= 0
              ? block.slice(firstNewline + 1)
              : block;

          return (
            <pre
              key={i}
              className="overflow-x-auto rounded-lg bg-muted/70 p-3 font-mono text-xs leading-relaxed text-foreground"
            >
              <code>{code.trimEnd()}</code>
            </pre>
          );
        }

        return (
          <div
            key={i}
            className="space-y-2 whitespace-pre-wrap break-words"
          >
            {block.split(/\n{2,}/).map((para, j) => (
              <p
                key={j}
                dangerouslySetInnerHTML={{
                  __html: inlineFormat(para),
                }}
              />
            ))}
          </div>
        );
      })}
    </div>
  );
}

function inlineFormat(text: string) {
  const escape = (s: string) =>
    s
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");

  let out = escape(text);

  out = out.replace(
    /\*\*(.+?)\*\*/g,
    "<strong>$1</strong>"
  );

  out = out.replace(
    /(^|[^*])\*([^*\n]+)\*/g,
    "$1<em>$2</em>"
  );

  out = out.replace(
    /_(.+?)_/g,
    "<em>$1</em>"
  );

  out = out.replace(
    /`([^`]+)`/g,
    '<code class="rounded bg-muted px-1 py-0.5 text-xs">$1</code>'
  );

  return out;
}