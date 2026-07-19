import { Sparkles, Zap, Code2, Smartphone, Globe, Cpu, Layers } from "lucide-react";
import { useEffect, useRef } from "react";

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
  onFill: (prompt: string) => void;
}

const quickActions = [
  { icon: Smartphone, label: "iOS App", prompt: "Generate a premium iOS app", color: "from-blue-500 to-cyan-400" },
  { icon: Cpu, label: "Android App", prompt: "Generate a premium Android app", color: "from-green-500 to-emerald-400" },
  { icon: Globe, label: "Website", prompt: "Generate a premium website landing page", color: "from-purple-500 to-pink-400" },
  { icon: Code2, label: "API", prompt: "Generate a REST API", color: "from-orange-500 to-yellow-400" },
  { icon: Layers, label: "Dashboard", prompt: "Generate a premium dashboard UI", color: "from-red-500 to-rose-400" },
  { icon: Zap, label: "Startup UI", prompt: "Generate a premium startup landing page", color: "from-indigo-500 to-violet-400" },
];

export default function WelcomeScreen({ model, suggestions, onPick , onFill }: Props) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    const particles: { x: number; y: number; vx: number; vy: number; size: number; opacity: number; color: string }[] = [];
    const colors = ["#6366f1", "#8b5cf6", "#ec4899", "#06b6d4", "#10b981"];

    for (let i = 0; i < 60; i++) {
      particles.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        vx: (Math.random() - 0.5) * 0.4,
        vy: (Math.random() - 0.5) * 0.4,
        size: Math.random() * 2.5 + 0.5,
        opacity: Math.random() * 0.5 + 0.1,
        color: colors[Math.floor(Math.random() * colors.length)],
      });
    }

    let animId: number;
    const animate = () => {
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      particles.forEach((p) => {
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
        if (p.y < 0 || p.y > canvas.height) p.vy *= -1;

        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fillStyle = p.color + Math.floor(p.opacity * 255).toString(16).padStart(2, "0");
        ctx.fill();
      });

      particles.forEach((p1, i) => {
        particles.slice(i + 1).forEach((p2) => {
          const dx = p1.x - p2.x;
          const dy = p1.y - p2.y;
          const dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < 120) {
            ctx.beginPath();
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.strokeStyle = `rgba(139, 92, 246, ${0.15 * (1 - dist / 120)})`;
            ctx.lineWidth = 0.5;
            ctx.stroke();
          }
        });
      });

      animId = requestAnimationFrame(animate);
    };

    animate();

    const handleResize = () => {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    };
    window.addEventListener("resize", handleResize);

    return () => {
      cancelAnimationFrame(animId);
      window.removeEventListener("resize", handleResize);
    };
  }, []);

  return (
    <div className="relative mx-auto flex min-h-full max-w-4xl flex-col items-center justify-center px-4 py-8 text-center overflow-y-auto">
      
      {/* Animated canvas background */}
      <canvas ref={canvasRef} className="fixed inset-0 pointer-events-none opacity-40" />

      {/* Glowing blobs */}
      <div className="fixed inset-0 pointer-events-none overflow-hidden">
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl animate-pulse" />
        <div className="absolute bottom-1/4 right-1/4 w-80 h-80 bg-indigo-500/10 rounded-full blur-3xl animate-pulse" style={{ animationDelay: "1s" }} />
        <div className="absolute top-1/2 left-1/2 w-64 h-64 bg-pink-500/8 rounded-full blur-3xl animate-pulse" style={{ animationDelay: "2s" }} />
      </div>

      {/* Content */}
      <div className="relative z-10 w-full">
        
        {/* Logo + Title */}
        <div className="mb-8">
          <div className="mx-auto mb-4 relative w-20 h-20">
            <div className="absolute inset-0 rounded-2xl bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 opacity-20 blur-xl animate-pulse" />
            <div className="relative flex h-20 w-20 items-center justify-center rounded-2xl bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 shadow-2xl">
              <Sparkles className="h-9 w-9 text-white" />
            </div>
          </div>

          <div className="mb-2">
            <span className="text-xs font-semibold tracking-widest text-purple-400 uppercase">Powered by QicForge</span>
          </div>

          <h1 className="text-4xl md:text-5xl font-bold tracking-tight mb-3">
            <span className="bg-gradient-to-r from-indigo-400 via-purple-400 to-pink-400 bg-clip-text text-transparent">
              AI Software
            </span>
            <br />
            <span className="text-foreground">Development Assistant</span>
          </h1>

          <p className="mx-auto max-w-lg text-sm text-muted-foreground">
            Chat with{" "}
            <span className="font-semibold text-purple-400">{model.name}</span>
            {" "}to generate iOS apps, Android apps, websites, APIs and solve engineering problems.
          </p>
        </div>

        {/* Quick Action Buttons */}
        <div className="mb-8 grid grid-cols-3 md:grid-cols-6 gap-2 max-w-2xl mx-auto">
          {quickActions.map((action, i) => (
            <button
              key={action.label}
              onClick={() => onFill(action.prompt)}
              className="group flex flex-col items-center gap-1.5 rounded-xl border border-white/10 bg-white/5 p-3 hover:bg-white/10 hover:border-white/20 transition-all duration-200 hover:-translate-y-1"
              style={{ animationDelay: `${i * 50}ms` }}
            >
              <div className={`p-1.5 rounded-lg bg-gradient-to-br ${action.color}`}>
                <action.icon className="h-3.5 w-3.5 text-white" />
              </div>
              <span className="text-xs font-medium text-muted-foreground group-hover:text-foreground transition-colors">{action.label}</span>
            </button>
          ))}
        </div>

        {/* Suggestion Cards */}
        <div className="grid w-full grid-cols-1 gap-2 sm:grid-cols-2 lg:grid-cols-3 max-w-3xl mx-auto">
          {suggestions.map((item, index) => (
            <button
              key={item.title}
              onClick={() => onFill(item.title)}
              className="group relative rounded-xl border border-white/10 bg-white/5 backdrop-blur-sm p-4 text-left transition-all duration-200 hover:-translate-y-0.5 hover:bg-white/10 hover:border-purple-500/30 hover:shadow-lg hover:shadow-purple-500/10"
              style={{ animationDelay: `${index * 60}ms` }}
            >
              <div className="absolute inset-0 rounded-xl bg-gradient-to-br from-purple-500/5 to-pink-500/5 opacity-0 group-hover:opacity-100 transition-opacity" />
              <p className="relative text-sm font-medium text-foreground">{item.title}</p>
              <p className="relative mt-1 text-xs text-muted-foreground">{item.subtitle}</p>
            </button>
          ))}
        </div>

        {/* Bottom tagline */}
        <div className="mt-8">
          <p className="text-xs text-muted-foreground/50">
            ✦ QicForge — Build faster with AI ✦
          </p>
        </div>
      </div>
    </div>
  );
}