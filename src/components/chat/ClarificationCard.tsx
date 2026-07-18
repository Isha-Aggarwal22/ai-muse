type ColorOption = { label: string; colors: string[] };
type FontOption = { label: string; heading: string; body: string };

type Props = {
  question: string;
  type?: "text" | "colors" | "fonts";
  options: (string | ColorOption | FontOption)[];
  onSelect: (value: string) => void;
};

export default function ClarificationCard({ question, type = "text", options, onSelect }: Props) {
  return (
    <div className="mt-2 rounded-xl border bg-card p-4 max-w-md">
      <p className="font-medium mb-3">{question}</p>
      <div className="flex flex-col gap-2">

        {type === "colors" && (options as ColorOption[]).map((opt, i) => (
          <button
            key={i}
            onClick={() => onSelect(opt.label)}
            className="flex items-center gap-3 rounded-lg border p-2 hover:bg-accent transition-colors text-left"
          >
            <div className="flex h-10 flex-1 overflow-hidden rounded-md">
              {opt.colors.map((c, j) => (
                <div key={j} className="flex-1" style={{ backgroundColor: c }} />
              ))}
            </div>
            <span className="text-sm font-medium w-24 shrink-0">{opt.label}</span>
          </button>
        ))}

        {type === "fonts" && (options as FontOption[]).map((opt, i) => (
          <button
            key={i}
            onClick={() => onSelect(opt.label)}
            className="flex flex-col gap-1 rounded-lg border px-4 py-3 hover:bg-accent transition-colors text-left"
          >
            <span style={{ fontFamily: opt.heading }} className="text-lg font-bold">
              {opt.heading}
            </span>
            <span style={{ fontFamily: opt.body }} className="text-sm text-muted-foreground">
              Body - {opt.body}
            </span>
          </button>
        ))}

        {type === "text" && (options as string[]).map((opt, i) => (
          <button
            key={i}
            onClick={() => onSelect(typeof opt === 'string' ? opt : (opt as any).label)}
            className="flex items-center gap-3 rounded-lg border px-4 py-2.5 text-left text-sm hover:bg-accent transition-colors"
          >
            <span className="flex h-6 w-6 items-center justify-center rounded-full bg-muted text-xs font-semibold">
              {i + 1}
            </span>
            {typeof opt === 'string' ? opt : (opt as any).label}
          </button>
        ))}
        
      </div>
    </div>
  );
}``