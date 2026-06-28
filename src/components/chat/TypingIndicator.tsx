import { Sparkles } from "lucide-react";

type ModelMeta = {
  name: string;
};

interface Props {
  model: ModelMeta;
}

export default function TypingIndicator({ model }: Props) {
  return (
    <div className="flex gap-3 animate-fade-in">
      <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white shadow-sm">
        <Sparkles className="h-4 w-4" />
      </div>

      <div className="flex flex-col gap-1">
        <span className="text-xs font-medium text-foreground/80">
          {model.name} is thinking...
        </span>

        <div className="flex items-center gap-1.5 rounded-2xl border border-border bg-card px-4 py-3">
          <span className="h-2 w-2 animate-bounce rounded-full bg-muted-foreground/60 [animation-delay:-0.3s]" />
          <span className="h-2 w-2 animate-bounce rounded-full bg-muted-foreground/60 [animation-delay:-0.15s]" />
          <span className="h-2 w-2 animate-bounce rounded-full bg-muted-foreground/60" />
        </div>
      </div>
    </div>
  );
}