import { useState } from "react";
import { Check, Copy, Sparkles, User } from "lucide-react";
import ArtifactCard from "@/components/artifacts/ArtifactCard";
import { cn } from "@/lib/utils";
import { FormattedContent } from "@/components/chat/FormattedContent";
import ClarificationCard from "@/components/chat/ClarificationCard";


type ModelMeta = {
  name: string;
  accent: string;
  glyph: string;
};

type Message = {
  id: number | string;
  role: "user" | "assistant";
  content: any;
  model?: "openai" | "gemini" | "claude";
  timestamp: number;
};

interface Props {
  message: Message;
  models: Record<string, ModelMeta>;
  formatTime: (ts: number) => string;
  onSelectOption?: (option: string) => void;
}

export default function MessageBubble({
  message,
  models,
  formatTime,
  onSelectOption,
}: Props) {


  const [copied, setCopied] = useState(false);

  const isUser = message.role === "user";

  const modelMeta = message.model
    ? models[message.model]
    : models.openai;

  async function copyMessage() {
    await navigator.clipboard.writeText(
      String(message.content)
    );

    setCopied(true);

    setTimeout(() => {
      setCopied(false);
    }, 1500);
  }

  return (
    <div
      id={`message-${message.id}`}
      className={cn(
        "flex gap-3 animate-fade-in",
        isUser && "flex-row-reverse"
      )}
    >
      <div
        className={cn(
          "flex h-8 w-8 shrink-0 items-center justify-center rounded-lg text-xs font-semibold shadow-sm",
          isUser
            ? "bg-primary text-primary-foreground"
            : "bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white"
        )}
      >
        {isUser ? (
          <User className="h-4 w-4" />
        ) : (
          <Sparkles className="h-4 w-4" />
        )}
      </div>

      <div
        className={cn(
          "flex min-w-0 max-w-[85%] flex-col gap-1",
          isUser && "items-end"
        )}
      >
        <div className="flex items-center gap-2 text-xs text-muted-foreground">
          <span className="font-medium text-foreground/80">
            {isUser ? "You" : modelMeta.name}
          </span>

          {!isUser && (
            <span
              className={cn(
                "rounded-full border px-1.5 py-0.5 text-[10px]",
                modelMeta.accent
              )}
            >
              {modelMeta.glyph}
            </span>
          )}

          <span>·</span>

          <span>
            {formatTime(message.timestamp)}
          </span>
        </div>

        <div
          className={cn(
            "group relative rounded-2xl px-4 py-2.5 text-sm leading-relaxed",
            isUser
              ? "bg-primary text-primary-foreground"
              : "border border-border bg-card text-card-foreground"
          )}
        >
          {(() => {
                let parsed = null;
                try {
                  parsed = typeof message.content === "string" ? JSON.parse(message.content) : message.content;
                } catch {}

                if (parsed?.kind === "clarification" && parsed?.question && parsed?.options && onSelectOption) {
                  return (
                    <ClarificationCard
                      question={parsed.question}
                      type={parsed.type}
                      options={parsed.options}
                      onSelect={onSelectOption}
                    />
                  );
                }

                return <FormattedContent content={message.content} />;
              })()}


          {!isUser && (
            <button
              onClick={copyMessage}
              className="absolute -bottom-2 -right-2 flex h-7 w-7 items-center justify-center rounded-md border border-border bg-background text-muted-foreground opacity-0 shadow-sm transition-opacity hover:text-foreground group-hover:opacity-100"
            >
              {copied ? (
                <Check className="h-3.5 w-3.5" />
              ) : (
                <Copy className="h-3.5 w-3.5" />
              )}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}