import { Sparkles } from "lucide-react";
import { cn } from "@/lib/utils";

type ModelMeta = {
  name: string;
  tagline: string;
  accent: string;
};

interface Suggestion {
  title: string;
  subtitle: string;
}

interface Props {
  model: ModelMeta;
  suggestions: Suggestion[];
  onPick: (prompt: string) => void;
}

export default function WelcomeScreen({
  model,
  suggestions,
  onPick,
}: Props) {
  return (
    <div className="mx-auto flex h-full max-w-3xl flex-col items-center justify-center px-4 py-12 text-center md:px-6">
      <div className="animate-fade-in">
        <div className="mx-auto mb-6 flex h-14 w-14 items-center justify-center rounded-2xl bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white shadow-lg">
          <Sparkles className="h-6 w-6" />
        </div>

        <h1 className="bg-gradient-to-br from-foreground to-foreground/60 bg-clip-text text-4xl font-semibold tracking-tight text-transparent md:text-5xl">
          AI Software Development Assistant
        </h1>

        <p className="mx-auto mt-3 max-w-xl text-base text-muted-foreground">
          Chat with{" "}
          <span className="font-medium text-foreground">
            {model.name}
          </span>
          {" "}to generate code, APIs, UI, documentation and solve software
          engineering problems.
        </p>
      </div>

      <div className="mt-10 grid w-full grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {suggestions.map((item, index) => (
          <button
            key={item.title}
            onClick={() => onPick(item.title)}
            className="group rounded-xl border border-border bg-card p-4 text-left shadow-sm transition-all hover:-translate-y-0.5 hover:border-foreground/20 hover:shadow-md animate-fade-in"
            style={{
              animationDelay: `${index * 60}ms`,
            }}
          >
            <p className="text-sm font-medium">
              {item.title}
            </p>

            <p className="mt-1 text-xs text-muted-foreground">
              {item.subtitle}
            </p>
          </button>
        ))}
      </div>
    </div>
  );
}