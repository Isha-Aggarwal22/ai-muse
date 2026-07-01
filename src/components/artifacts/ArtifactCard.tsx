import { Eye, Code2, Copy, Download } from "lucide-react";

type Props = {
  artifact: any;
  onPreview: () => void;
  onCode: () => void;
  onCopy: () => void;
  onExport: () => void;
};

export default function ArtifactCard({
  artifact,
  onPreview,
  onCode,
  onCopy,
  onExport,
}: Props) {
  return (
    <div className="mt-4 rounded-xl border bg-card p-4 shadow-sm">

      <h3 className="text-lg font-semibold">
        {artifact.title}
      </h3>

      <p className="mt-1 text-sm text-muted-foreground">
      {artifact.content?.framework === "android"
          ? "Android Project"
          : artifact.content?.framework === "ios"
          ? "iOS Project"
          : artifact.content?.framework === "html"
          ? "HTML Project"
          : "React UI Project"}
      </p>

      <div className="mt-4 flex flex-wrap gap-2">

        <button
          onClick={onPreview}
          className="flex items-center gap-2 rounded-lg border px-3 py-2 text-sm font-medium transition-all duration-200 hover:bg-accent hover:scale-105 hover:shadow-md active:scale-95"
        >
          <Eye className="h-4 w-4 transition-transform duration-200 group-hover:rotate-12" />
          Preview
        </button>

        <button
          onClick={onCode}
          className="flex items-center gap-2 rounded-lg border px-3 py-2 text-sm font-medium transition-all duration-200 hover:bg-accent hover:scale-105 hover:shadow-md active:scale-95"
        >
          <Code2 className="h-4 w-4" />
          Code
        </button>

        <button
          onClick={onCopy}
          className="flex items-center gap-2 rounded-lg border px-3 py-2 text-sm font-medium transition-all duration-200 hover:bg-accent hover:scale-105 hover:shadow-md active:scale-95"
        >
          <Copy className="h-4 w-4" />
          Copy
        </button>

        <button
          onClick={onExport}
          className="flex items-center gap-2 rounded-lg border px-3 py-2 text-sm font-medium transition-all duration-200 hover:bg-accent hover:scale-105 hover:shadow-md active:scale-95"
        >
          <Download className="h-4 w-4" />
          Export
        </button>

      </div>
    </div>
  );
}