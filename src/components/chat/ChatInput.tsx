import { Send,Square } from "lucide-react";
import { cn } from "@/lib/utils";
import type { RefObject, KeyboardEvent } from "react";

type ModelMeta = {
  name: string;
  ring: string;
  accent: string;
};

interface Props {
  model: ModelMeta;
  input: string;
  isTyping: boolean;
  textareaRef: RefObject<HTMLTextAreaElement | null>;
  onStop: () => void;

  onKeyDown: (e: KeyboardEvent<HTMLTextAreaElement>) => void;
  onChange: (value: string) => void;
  onSend: () => void;
}

export default function ChatInput({
  model,
  input,
  isTyping,
  textareaRef,
  onChange,
  onSend,
  onStop,
  onKeyDown,
}: Props) {
  return (
    <div className="border-t border-border bg-background/80 backdrop-blur-md">
      <div className="mx-auto max-w-3xl px-4 py-4 md:px-6">
        <div
          className={cn(
            "group flex flex-col gap-2 rounded-2xl border border-border bg-card p-3 shadow-sm transition-all focus-within:ring-2",
            model.ring
          )}
        >
          <textarea
            ref={textareaRef}
            value={input}
            onChange={(e) => onChange(e.target.value)}
            onKeyDown={onKeyDown}
            placeholder={`Message ${model.name}...`}
            rows={1}
            maxLength={4000}
            className="max-h-48 min-h-[24px] w-full resize-none bg-transparent px-2 py-1 text-sm outline-none placeholder:text-muted-foreground"
            style={{
              height: "auto",
            }}
            onInput={(e) => {
              const el = e.currentTarget;
              el.style.height = "auto";
              el.style.height =
                Math.min(el.scrollHeight, 192) + "px";
            }}
          />

          <div className="flex items-center justify-between gap-2">
            <div className="flex items-center gap-2 text-xs text-muted-foreground">
              <span
                className={cn(
                  "rounded-full border px-2 py-0.5",
                  model.accent
                )}
              >
                {model.name}
              </span>

              <span className="hidden sm:inline">
                Enter to send · Shift+Enter for newline
              </span>
            </div>

            <div className="flex items-center gap-3">
              <span className="text-xs tabular-nums text-muted-foreground">
                {input.length}/4000
              </span>

              <button
                onClick={isTyping ? onStop : onSend}
                disabled={!isTyping && !input.trim()}
                className="flex h-9 w-9 items-center justify-center rounded-lg bg-primary text-primary-foreground shadow-sm transition-all hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-40"
            >
                {isTyping ? (
                    <Square className="h-4 w-4 fill-current" />
                ) : (
                    <Send className="h-4 w-4" />
                )}
            </button>
            </div>
          </div>
        </div>

        <p className="mt-2 text-center text-[11px] text-muted-foreground">
          AI can make mistakes. Verify important information.
        </p>
      </div>
    </div>
  );
}