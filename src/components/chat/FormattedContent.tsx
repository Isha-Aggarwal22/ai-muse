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

    prose-table:table-auto
    prose-table:border-collapse
    prose-table:w-full

    prose-th:border
    prose-th:px-3
    prose-th:py-2
    prose-th:bg-muted
    prose-th:text-left

    prose-td:border
    prose-td:px-3
    prose-td:py-2

    prose-pre:overflow-x-auto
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