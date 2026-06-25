import { useEffect, useState } from "react";
import { startPreview } from "@/preview/PreviewManager";

type Props = {
  artifact: any;
};

export default function PreviewPanel({
  artifact,
}: Props) {

  const [url, setUrl] = useState("");

  useEffect(() => {

    async function load() {

      const preview = await startPreview(
        artifact.content
      );

      setUrl(preview);

    }

    load();

  }, [artifact]);

  if (!url) {

    return (
      <div className="flex h-full items-center justify-center">
        Starting Preview...
      </div>
    );

  }

  return (

    <iframe
      src={url}
      className="h-full w-full border-0"
    />

  );

}