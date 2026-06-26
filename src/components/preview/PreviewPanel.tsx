import { useEffect, useState } from "react";
import { startPreview } from "@/api/previewApi";

type Props = {
  artifact: any;
};

export default function PreviewPanel({ artifact }: Props) {
  const [url, setUrl] = useState("");

  useEffect(() => {
    async function load() {
      try {
        const result = await startPreview(
          artifact.content
        );

        setUrl(result.previewUrl);
      } catch (err) {
        console.error(err);
      }
    }

    if (artifact) {
      load();
    }
  }, [artifact]);

  if (!url) {
    return (
      <div className="flex h-full w-full items-center justify-center">
        Starting Preview...
      </div>
    );
  }

  return (
    <div className="h-full w-full">
      <iframe
        src={url}
        title="Preview"
        className="h-full w-full border-0"
      />
    </div>
  );
}