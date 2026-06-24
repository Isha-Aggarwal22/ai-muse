import { createFileRoute } from "@tanstack/react-router";
import { useState, useRef, useEffect, useCallback } from "react";
import {
  Plus,
  MessageSquare,
  Settings,
  PanelLeftClose,
  PanelLeft,
  Send,
  Copy,
  Check,
  Trash2,
  Sun,
  Moon,
  Sparkles,
  ChevronDown,
  Menu,
  X,
  User,
  PencilLine,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { cn } from "@/lib/utils";
import {
  getChats,
  createChat,
  updateChat,
  deleteChat,
} from "@/services/chatApi";

import {
  createMessage,
  getMessages,
} from "@/services/messageApi";


export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "AI Model Chatbot — Multi-Model Assistant" },
      {
        name: "description",
        content:
          "Chat with OpenAI, Gemini, or Claude in a single sleek interface. Switch models on the fly.",
      },
      { property: "og:title", content: "AI Model Chatbot" },
      {
        property: "og:description",
        content: "A modern multi-model AI chat experience.",
      },
    ],
  }),
  component: ChatApp,
});

type ModelId = "openai" | "gemini" | "claude";

interface ModelMeta {
  id: ModelId;
  name: string;
  tagline: string;
  accent: string; // tailwind classes for badge bg/text
  ring: string; // ring color class
  dot: string;
  glyph: string;
}

const MODELS: Record<ModelId, ModelMeta> = {
  openai: {
    id: "openai",
    name: "OpenAI",
    tagline: "GPT-style reasoning, broad knowledge, and creative output.",
    accent: "bg-emerald-500/15 text-emerald-600 dark:text-emerald-400 border-emerald-500/30",
    ring: "ring-emerald-500/40",
    dot: "bg-emerald-500",
    glyph: "GPT",
  },
  gemini: {
    id: "gemini",
    name: "Gemini",
    tagline: "Google's multimodal model for fast, grounded responses.",
    accent: "bg-sky-500/15 text-sky-600 dark:text-sky-400 border-sky-500/30",
    ring: "ring-sky-500/40",
    dot: "bg-sky-500",
    glyph: "GEM",
  },
  claude: {
    id: "claude",
    name: "Claude",
    tagline: "Anthropic's thoughtful assistant with a calm, careful tone.",
    accent: "bg-orange-500/15 text-orange-600 dark:text-orange-400 border-orange-500/30",
    ring: "ring-orange-500/40",
    dot: "bg-orange-500",
    glyph: "CLA",
  },
};

interface Message {
  id: number | string;
  role: "user" | "assistant";
  content: any;
  model?: ModelId;
  timestamp: number;
}

interface Chat {
  id: number;
  title: string;
  messages: Message[];
  model: ModelId;
}

const SUGGESTIONS = [
  { title: "Explain LangChain", subtitle: "What it is & why it matters" },
  { title: "What is FastAPI?", subtitle: "A quick technical overview" },
  { title: "Binary search in Python", subtitle: "Write a clean function" },
  { title: "Retrieval Augmented Generation", subtitle: "Explain how RAG works" },
  { title: "React vs Next.js", subtitle: "Compare the two frameworks" },
  { title: "Machine Learning simply", subtitle: "Explain like I'm new" },
];

const MOCK_REPLIES = [
  "Great question. Here's a concise overview:\n\n- **Key idea**: think of it as a layered system where each component has a clear responsibility.\n- **In practice**: you typically wire inputs through a pipeline, transform them, and surface results.\n- **Why it matters**: it scales cleanly and stays readable as your project grows.\n\nWant me to go deeper on any specific part?",
  "Here's how I'd approach it:\n\n1. Start with the simplest version that works.\n2. Add structure only when the problem demands it.\n3. Measure, then optimize the slow parts.\n\nLet me know if you'd like a code example.",
  "```python\ndef binary_search(arr, target):\n    lo, hi = 0, len(arr) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if arr[mid] == target:\n            return mid\n        if arr[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n```\n\nRuns in **O(log n)** on a sorted array.",
  "Short version: it's a pattern that combines a retriever (which fetches relevant context) with a generator (an LLM) so the model can answer with grounded, up-to-date information instead of relying solely on what it memorized during training.",
  "Happy to help — could you share a bit more about your use case? With a few specifics I can tailor the answer.",
];

function uid() {
  return Math.random().toString(36).slice(2, 10);
}

function formatTime(ts: number) {
  return new Date(ts).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

function mockReply(prompt: string, model: ModelId) {
  const base = MOCK_REPLIES[Math.floor(Math.random() * MOCK_REPLIES.length)];
  return `*(${MODELS[model].name})* ${base}\n\n_You asked: "${prompt.slice(0, 80)}${prompt.length > 80 ? "…" : ""}"_`;
}

function ChatApp() {
  const [dark, setDark] = useState(true);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [model, setModel] = useState<ModelId>("openai");
  const [input, setInput] = useState("");
  const [isTyping, setIsTyping] = useState(false);
  const [chats, setChats] = useState<Chat[]>([]);
  const [activeId, setActiveId] =useState<number | null>(null);
  const scrollRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => {
    if (!activeId && chats[0]) setActiveId(chats[0].id);
  }, [activeId, chats]);

  useEffect(() => {
    document.documentElement.classList.toggle("dark", dark);
  }, [dark]);

  const activeChat = chats.find((c) => c.id === activeId) ?? chats[0];

  useEffect(() => {
    scrollRef.current?.scrollTo({
      top: scrollRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [activeChat?.messages.length, isTyping]);

  useEffect(() => {
    loadChats();
  }, []);
  
  const loadChats = async () => {
    try {
      const data = await getChats();
  
      setChats(
        data.map((chat: any) => ({
          ...chat,
          messages: [],
        }))
      );
    } catch (error) {
      console.error(error);
    }
  };

  const updateActive = useCallback(
    (updater: (c: Chat) => Chat) => {
      setChats((prev) => prev.map((c) => (c.id === activeId ? updater(c) : c)));
    },
    [activeId],
  );

  const newChat = async () => {
    try {
      const chat = await createChat(
        "New Chat",
        model
      );
  
      const newDbChat: Chat = {
        ...chat,
        messages: [],
      };
  
      setChats((prev) => [
        newDbChat,
        ...prev,
      ]);
  
      setActiveId(chat.id);
  
      setMobileOpen(false);
  
    } catch (error) {
      console.error(error);
    }
  };
  const renameChat = async (
    chatId: number,
    currentTitle: string
  ) => {
  
    const newTitle = prompt(
      "Enter new chat name",
      currentTitle
    );
  
    if (!newTitle) return;
  
    try {
  
      await updateChat(
        chatId,
        newTitle
      );
  
      setChats((prev) =>
        prev.map((chat) =>
          chat.id === chatId
            ? {
                ...chat,
                title: newTitle,
              }
            : chat
        )
      );
  
    } catch (error) {
      console.error(error);
    }
  };
    
  const removeChat = async (
    chatId: number
  ) => {
  
    const confirmed = window.confirm(
      "Delete this chat?"
    );
  
    if (!confirmed) return;
  
    try {
  
      await deleteChat(chatId);
  
      setChats((prev) =>
        prev.filter(
          (chat) => chat.id !== chatId
        )
      );
  
      if (activeId === chatId) {
        setActiveId(null);
      }
  
    } catch (error) {
      console.error(error);
    }
  };

  const clearChat = () => {
    updateActive((c) => ({ ...c, messages: [], title: "New chat" }));
  };

  const send = async(text?: string) => {
    const content = (text ?? input).trim();
    if (!content || isTyping) return;
    const userMsg: Message = {
      id: uid(),
      role: "user",
      content,
      timestamp: Date.now(),
    };
    if (!activeId) return;

    updateActive((c) => ({
      ...c,
      messages: [...c.messages, userMsg],
      title: c.messages.length === 0 ? content.slice(0, 40) : c.title,
      model,
    }));
    await updateChat(
      activeId,
      content.slice(0, 40)
    );
    setInput("");
    setIsTyping(true);

    try {
      const response = await fetch(
        "http://localhost:8000/chat",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            chat_id: activeId,
            message: content,
            model: model,
          }),
        }
      );
    
      const data = await response.json();
      console.log("RESPONSE:", data.response);
      console.log("TYPE:", typeof data.response);
    
      const aiMsg: Message = {
        id: uid(),
        role: "assistant",
        content: data.response,
        model,
        timestamp: Date.now(),
      };
    
      updateActive((c) => ({
        ...c,
        messages: [...c.messages, aiMsg],
      }));
    }
    catch(error){
      console.error(error);
    }
    finally{
      setIsTyping(false);
    }
  };

  const handleKey = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      send();
    }
  };

  // Keyboard shortcut: Cmd/Ctrl+K = new chat, Cmd/Ctrl+B = sidebar
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        newChat();
      }
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "b") {
        e.preventDefault();
        setSidebarOpen((s) => !s);
      }
    };
    window.addEventListener("keydown", handler);
    return () => window.removeEventListener("keydown", handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [model]);

  const activeModel = MODELS[model];

  return (
    <div className="flex h-screen w-full overflow-hidden bg-background text-foreground">
      {/* Mobile overlay */}
      {mobileOpen && (
        <div
          className="fixed inset-0 z-40 bg-black/50 backdrop-blur-sm md:hidden"
          onClick={() => setMobileOpen(false)}
        />
      )}

      {/* Sidebar */}
      <aside
        className={cn(
          "fixed inset-y-0 left-0 z-50 flex flex-col border-r border-border bg-sidebar text-sidebar-foreground transition-all duration-300 md:relative",
          sidebarOpen ? "w-72" : "w-0 md:w-16",
          mobileOpen ? "translate-x-0" : "-translate-x-full md:translate-x-0",
        )}
      >
        <div className="flex h-14 items-center justify-between gap-2 border-b border-sidebar-border px-3">
          <div className={cn("flex items-center gap-2 overflow-hidden", !sidebarOpen && "md:hidden")}>
            <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white shadow-md">
              <Sparkles className="h-4 w-4" />
            </div>
            <span className="truncate font-semibold tracking-tight">QicForge</span>
          </div>
          <button
            onClick={() => {
              setSidebarOpen((s) => !s);
              setMobileOpen(false);
            }}
            className="rounded-md p-1.5 text-sidebar-foreground/70 hover:bg-sidebar-accent hover:text-sidebar-foreground"
            aria-label="Toggle sidebar"
          >
            {sidebarOpen ? <PanelLeftClose className="h-4 w-4" /> : <PanelLeft className="h-4 w-4" />}
          </button>
        </div>

        <div className="p-3">
          <button
            onClick={newChat}
            className={cn(
              "group flex w-full items-center gap-2 rounded-lg border border-sidebar-border bg-sidebar-accent/50 px-3 py-2.5 text-sm font-medium transition-all hover:bg-sidebar-accent hover:shadow-sm",
              !sidebarOpen && "md:justify-center md:px-2",
            )}
          >
            <Plus className="h-4 w-4 shrink-0" />
            {sidebarOpen && <span>New chat</span>}
          </button>
        </div>

        <div className="flex-1 overflow-y-auto px-2 pb-2">
          {sidebarOpen && (
            <p className="px-2 py-1.5 text-xs font-medium uppercase tracking-wider text-sidebar-foreground/50">
              Recent
            </p>
          )}
          <div className="flex flex-col gap-0.5">
            {chats.map((c) => (
              <button
                key={c.id}
                onClick={async () => {
                  setActiveId(c.id);
                  setModel(c.model);
                  setMobileOpen(false);
                
                  try {
                    const messages = await getMessages(c.id);
                
                    setChats((prev) =>
                      prev.map((chat) =>
                        chat.id === c.id
                          ? {
                              ...chat,
                              messages: messages.map((m: any) => ({
                                id: m.id,
                                role: m.role,
                                content: m.content,
                              })),
                            }
                          : chat
                      )
                    );
                  } catch (error) {
                    console.error(error);
                  }
                }}
                className={cn(
                  "group flex items-center gap-2 truncate rounded-lg px-3 py-2 text-left text-sm transition-colors",
                  c.id === activeId
                    ? "bg-sidebar-accent text-sidebar-accent-foreground"
                    : "text-sidebar-foreground/80 hover:bg-sidebar-accent/60",
                  !sidebarOpen && "md:justify-center md:px-2",
                )}
                title={c.title}
              >
                <MessageSquare className="h-4 w-4 shrink-0 opacity-70" />
                {sidebarOpen && (
  <div className="flex items-center gap-2 w-full">

    <span className="truncate flex-1">
      {c.title}
    </span>

    <button
  onClick={(e) => {
    e.stopPropagation();
    renameChat(c.id, c.title);
  }}
  className="text-muted-foreground hover:text-foreground"
>
<PencilLine className="h-4 w-4" />
</button>

<button
  onClick={(e) => {
    e.stopPropagation();
    removeChat(c.id);
  }}
  className="text-muted-foreground hover:text-red-500"
>
  <Trash2 className="h-4 w-4" />
</button>

  </div>
)}
              </button>
            ))}
          </div>
        </div>

      </aside>

      {/* Main area */}
      <main className="flex min-w-0 flex-1 flex-col">
        {/* Header */}
        <header className="flex h-14 items-center justify-between gap-2 border-b border-border bg-background/60 px-3 backdrop-blur-md md:px-6">
          <div className="flex min-w-0 items-center gap-2">
            <button
              className="rounded-md p-2 hover:bg-accent md:hidden"
              onClick={() => setMobileOpen(true)}
              aria-label="Open menu"
            >
              <Menu className="h-5 w-5" />
            </button>

            <DropdownMenu>
              <DropdownMenuTrigger asChild>
                <button className="flex items-center gap-2 rounded-lg border border-border bg-card px-3 py-1.5 text-sm font-medium shadow-sm transition-colors hover:bg-accent">
                  <span className={cn("h-2 w-2 rounded-full", activeModel.dot)} />
                  <span>{activeModel.name}</span>
                  <ChevronDown className="h-3.5 w-3.5 opacity-60" />
                </button>
              </DropdownMenuTrigger>
              <DropdownMenuContent align="start" className="w-64">
                {Object.values(MODELS).map((m) => (
                  <DropdownMenuItem
                    key={m.id}
                    onClick={() => setModel(m.id)}
                    className="flex items-start gap-3 py-2.5"
                  >
                    <span className={cn("mt-1.5 h-2 w-2 shrink-0 rounded-full", m.dot)} />
                    <div className="flex-1">
                      <div className="flex items-center gap-2">
                        <span className="font-medium">{m.name}</span>
                        {m.id === model && <Check className="h-3.5 w-3.5 text-primary" />}
                      </div>
                      <p className="text-xs text-muted-foreground">{m.tagline}</p>
                    </div>
                  </DropdownMenuItem>
                ))}
              </DropdownMenuContent>
            </DropdownMenu>

            <span
              className={cn(
                "hidden rounded-full border px-2.5 py-0.5 text-xs font-medium sm:inline-flex",
                activeModel.accent,
              )}
            >
              {activeModel.glyph}
            </span>

            <h1 className="ml-2 hidden truncate text-sm font-medium text-muted-foreground md:block">
              {activeChat?.title ?? "New chat"}
            </h1>
          </div>

          <div className="flex items-center gap-1">
            {activeChat && activeChat.messages.length > 0 && (
              <Button
                variant="ghost"
                size="sm"
                onClick={clearChat}
                className="hidden gap-1.5 text-muted-foreground hover:text-foreground sm:inline-flex"
              >
                <Trash2 className="h-4 w-4" />
                Clear
              </Button>
            )}
            <button
              onClick={() => setDark((d) => !d)}
              className="rounded-md p-2 text-muted-foreground hover:bg-accent hover:text-foreground"
              aria-label="Toggle theme"
            >
              {dark ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
            </button>
          </div>
        </header>

        {/* Messages */}
        <div ref={scrollRef} className="flex-1 overflow-y-auto">
          {activeChat && activeChat.messages.length === 0 ? (
            <WelcomeScreen model={activeModel} onPick={(p) => send(p)} />
          ) : (
            <div className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8 md:px-6">
              {activeChat?.messages.map((m) => (
                <MessageBubble key={m.id} message={m} />
              ))}
              {isTyping && <TypingIndicator model={activeModel} />}
            </div>
          )}
        </div>

        {/* Input */}
        <div className="border-t border-border bg-background/80 backdrop-blur-md">
          <div className="mx-auto max-w-3xl px-4 py-4 md:px-6">
            <div
              className={cn(
                "group flex flex-col gap-2 rounded-2xl border border-border bg-card p-3 shadow-sm transition-all focus-within:ring-2",
                activeModel.ring,
              )}
            >
              <textarea
                ref={textareaRef}
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={handleKey}
                placeholder={`Message ${activeModel.name}...`}
                rows={1}
                maxLength={4000}
                className="max-h-48 min-h-[24px] w-full resize-none bg-transparent px-2 py-1 text-sm outline-none placeholder:text-muted-foreground"
                style={{
                  height: "auto",
                }}
                onInput={(e) => {
                  const el = e.currentTarget;
                  el.style.height = "auto";
                  el.style.height = Math.min(el.scrollHeight, 192) + "px";
                }}
              />
              <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-2 text-xs text-muted-foreground">
                  <span className={cn("rounded-full border px-2 py-0.5", activeModel.accent)}>
                    {activeModel.name}
                  </span>
                  <span className="hidden sm:inline">Enter to send · Shift+Enter for newline</span>
                </div>
                <div className="flex items-center gap-3">
                  <span className="text-xs tabular-nums text-muted-foreground">
                    {input.length}/4000
                  </span>
                  <button
                    onClick={() => send()}
                    disabled={!input.trim() || isTyping}
                    className={cn(
                      "flex h-9 w-9 items-center justify-center rounded-lg bg-primary text-primary-foreground shadow-sm transition-all hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-40",
                    )}
                    aria-label="Send message"
                  >
                    <Send className="h-4 w-4" />
                  </button>
                </div>
              </div>
            </div>
            <p className="mt-2 text-center text-[11px] text-muted-foreground">
              Responses are simulated for demo purposes.
            </p>
          </div>
        </div>
      </main>
    </div>
  );
}

function WelcomeScreen({
  model,
  onPick,
}: {
  model: ModelMeta;
  onPick: (prompt: string) => void;
}) {
  return (
    <div className="mx-auto flex h-full max-w-3xl flex-col items-center justify-center px-4 py-12 text-center md:px-6">
      <div className="animate-fade-in">
        <div className="mx-auto mb-6 flex h-14 w-14 items-center justify-center rounded-2xl bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white shadow-lg">
          <Sparkles className="h-6 w-6" />
        </div>
        <h1 className="bg-gradient-to-br from-foreground to-foreground/60 bg-clip-text text-4xl font-semibold tracking-tight text-transparent md:text-5xl">
          AI Multi-Model Assistant
        </h1>
        <p className="mx-auto mt-3 max-w-xl text-base text-muted-foreground">
          Choose between <span className="font-medium text-foreground">OpenAI</span>,{" "}
          <span className="font-medium text-foreground">Gemini</span>, or{" "}
          <span className="font-medium text-foreground">Claude</span>. You're chatting with{" "}
          <span className={cn("rounded-full border px-2 py-0.5 text-xs font-medium", model.accent)}>
            {model.name}
          </span>{" "}
          — {model.tagline}
        </p>
      </div>

      <div className="mt-10 grid w-full grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {SUGGESTIONS.map((s, i) => (
          <button
            key={s.title}
            onClick={() => onPick(s.title)}
            className="group rounded-xl border border-border bg-card p-4 text-left shadow-sm transition-all hover:-translate-y-0.5 hover:border-foreground/20 hover:shadow-md animate-fade-in"
            style={{ animationDelay: `${i * 60}ms` }}
          >
            <p className="text-sm font-medium">{s.title}</p>
            <p className="mt-1 text-xs text-muted-foreground">{s.subtitle}</p>
          </button>
        ))}
      </div>
    </div>
  );
}

function MessageBubble({ message }: { message: Message }) {
  const [copied, setCopied] = useState(false);
  const isUser = message.role === "user";
  const modelMeta = message.model ? MODELS[message.model] : MODELS.openai;

  const copy = async () => {
    await navigator.clipboard.writeText(message.content);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  };

  return (
    <div className={cn("flex gap-3 animate-fade-in", isUser && "flex-row-reverse")}>
      <div
        className={cn(
          "flex h-8 w-8 shrink-0 items-center justify-center rounded-lg text-xs font-semibold shadow-sm",
          isUser
            ? "bg-primary text-primary-foreground"
            : "bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white",
        )}
      >
        {isUser ? <User className="h-4 w-4" /> : <Sparkles className="h-4 w-4" />}
      </div>

      <div className={cn("flex min-w-0 max-w-[85%] flex-col gap-1", isUser && "items-end")}>
        <div className="flex items-center gap-2 text-xs text-muted-foreground">
          <span className="font-medium text-foreground/80">
            {isUser ? "You" : modelMeta.name}
          </span>
          {!isUser && (
            <span className={cn("rounded-full border px-1.5 py-0.5 text-[10px]", modelMeta.accent)}>
              {modelMeta.glyph}
            </span>
          )}
          <span>·</span>
          <span>{formatTime(message.timestamp)}</span>
        </div>

        <div
          className={cn(
            "group relative rounded-2xl px-4 py-2.5 text-sm leading-relaxed",
            isUser
              ? "bg-primary text-primary-foreground"
              : "border border-border bg-card text-card-foreground",
          )}
        >
          <FormattedContent content={message.content} />
          {!isUser && (
            <button
              onClick={copy}
              className="absolute -bottom-2 -right-2 flex h-7 w-7 items-center justify-center rounded-md border border-border bg-background text-muted-foreground opacity-0 shadow-sm transition-opacity hover:text-foreground group-hover:opacity-100"
              aria-label="Copy response"
            >
              {copied ? <Check className="h-3.5 w-3.5" /> : <Copy className="h-3.5 w-3.5" />}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}

function FormattedContent({
  content,
}: {
  content?: any;
}) {

  if (!content) {
    return null;
    
  }
  if (
    typeof content === "object" &&
    content?.type === "api_design"
  ) {
    return (
      <div className="space-y-3">
        <h3 className="font-semibold text-base">
          {content.title}
        </h3>
  
        <table className="w-full border rounded-lg overflow-hidden">
          <thead>
            <tr className="border-b">
              <th className="p-2 text-left">Method</th>
              <th className="p-2 text-left">Path</th>
              <th className="p-2 text-left">Name</th>
            </tr>
          </thead>
  
          <tbody>
            {content.apis?.map(
              (api: any, index: number) => (
                <tr
                  key={index}
                  className="border-b"
                >
                  <td className="p-2">
                    {api.method}
                  </td>
  
                  <td className="p-2 font-mono">
                    {api.path}
                  </td>
  
                  <td className="p-2">
                    {api.name}
                  </td>
                </tr>
              )
            )}
          </tbody>
        </table>
      </div>
    );
  }
  const blocks = content.split(/```/);
  return (
    <div className="space-y-2">
      {blocks.map((block: string, i: number) => {
        if (i % 2 === 1) {
          const firstNewline = block.indexOf("\n");
          const code = firstNewline >= 0 ? block.slice(firstNewline + 1) : block;
          return (
            <pre
              key={i}
              className="overflow-x-auto rounded-lg bg-muted/70 p-3 font-mono text-xs leading-relaxed text-foreground"
            >
              <code>{code.trimEnd()}</code>
            </pre>
          );
        }
        return (
          <div key={i} className="space-y-2 whitespace-pre-wrap break-words">
            {block.split(/\n{2,}/).map((para, j) => (
              <p key={j} dangerouslySetInnerHTML={{ __html: inlineFormat(para) }} />
            ))}
          </div>
        );
      })}
    </div>
  );
}

function inlineFormat(text: string) {
  const escape = (s: string) =>
    s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  let out = escape(text);
  out = out.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  out = out.replace(/(^|[^*])\*([^*\n]+)\*/g, "$1<em>$2</em>");
  out = out.replace(/_(.+?)_/g, "<em>$1</em>");
  out = out.replace(/`([^`]+)`/g, '<code class="rounded bg-muted px-1 py-0.5 text-xs">$1</code>');
  return out;
}

function TypingIndicator({ model }: { model: ModelMeta }) {
  return (
    <div className="flex gap-3 animate-fade-in">
      <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 text-white shadow-sm">
        <Sparkles className="h-4 w-4" />
      </div>
      <div className="flex flex-col gap-1">
        <span className="text-xs font-medium text-foreground/80">{model.name} is thinking...</span>
        <div className="flex items-center gap-1.5 rounded-2xl border border-border bg-card px-4 py-3">
          <span className="h-2 w-2 animate-bounce rounded-full bg-muted-foreground/60 [animation-delay:-0.3s]" />
          <span className="h-2 w-2 animate-bounce rounded-full bg-muted-foreground/60 [animation-delay:-0.15s]" />
          <span className="h-2 w-2 animate-bounce rounded-full bg-muted-foreground/60" />
        </div>
      </div>
    </div>
  );
}
