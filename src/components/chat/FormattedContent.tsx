import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeHighlight from "rehype-highlight";
import "highlight.js/styles/github-dark.css";

import { ApiArtifact } from "../artifacts/ApiArtifacts";

export function FormattedContent({
  content,
}: {
  content?: any;
}) {
  if (!content) return null;

  let parsedContent = content;

  // Parse JSON string from DB if possible
  if (typeof content === "string") {
    try {
      parsedContent = JSON.parse(content);
    } catch {
      parsedContent = content;
    }
  }

  // Render API artifacts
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

  // Extract text for normal chat responses
  let textContent = "";

  if (typeof parsedContent === "string") {
    textContent = parsedContent;
  } else if (
    parsedContent &&
    typeof parsedContent === "object" &&
    "text" in parsedContent
  ) {
    textContent = String(parsedContent.text);
  } else {
    textContent = JSON.stringify(parsedContent, null, 2);
  }

  // Replace escaped newlines if present
  textContent = textContent.replace(/\\n/g, "\n");

  return (
    <div
      className="
        prose
        prose-sm
        dark:prose-invert
        max-w-none
        prose-headings:font-semibold
        prose-headings:text-foreground
        prose-p:text-foreground
        prose-li:text-foreground
        prose-strong:text-foreground
        prose-code:text-foreground
        prose-pre:bg-muted
        prose-pre:border
        prose-pre:border-border
        prose-table:w-full
      "
    >
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        rehypePlugins={[rehypeHighlight]}
      >
        {textContent}
      </ReactMarkdown>
    </div>
  );
}