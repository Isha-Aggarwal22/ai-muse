import { createFileRoute } from "@tanstack/react-router";
import { useState, useRef, useEffect } from "react";
import ArtifactCard from "@/components/artifacts/ArtifactCard";
import ArtifactPreview from "@/components/artifacts/ArtifactPreview";
import PreviewDialog from "@/components/preview/PreviewDialog";
import WorkspaceHeader from "@/components/layout/WorkspaceHeader";
import { useArtifacts } from "@/hooks/useArtifacts";
import WelcomeScreen from "@/components/chat/WelcomeScreen";
import TypingIndicator from "@/components/chat/TypingIndicator";
import MessageBubble from "@/components/chat/MessageBubble";
import { cn } from "@/lib/utils";
import { useChat } from "@/hooks/useChat";
import { getArtifacts } from "@/api/artifactApi";
import { getMessages} from "@/api/chat/messageApi";
import { useSendMessage } from "@/hooks/useSendMessage";
import ChatSidebar from "@/components/chat/ChatSidebar";
import ChatInput from "@/components/chat/ChatInput";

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

const SUGGESTIONS = [
  { title: "Explain LangChain", subtitle: "What it is & why it matters" },
  { title: "What is FastAPI?", subtitle: "A quick technical overview" },
  { title: "Binary search in Python", subtitle: "Write a clean function" },
  { title: "Retrieval Augmented Generation", subtitle: "Explain how RAG works" },
  { title: "React vs Next.js", subtitle: "Compare the two frameworks" },
  { title: "Machine Learning simply", subtitle: "Explain like I'm new" },
];

function formatTime(ts: number) {
  return new Date(ts).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}


function ChatApp() {
  const [dark, setDark] = useState(true);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [model, setModel] = useState<ModelId>("openai");
  const [input, setInput] = useState("");
  const [isTyping, setIsTyping] = useState(false);
  const {
    chats,
    setChats,
    activeChat,
    activeId,
    setActiveId,
    newChat,
    renameChat,
    removeChat,
    clearChat,
    updateActive,
}=useChat(model);
const {

  send,
  
  }=useSendMessage({
  activeId,
  model,
  updateActive,
  setInput,
  setIsTyping,
  });
  const scrollRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);


  useEffect(() => {
    document.documentElement.classList.toggle("dark", dark);
  }, [dark]);
  const {
    artifacts,
    setArtifacts,
    selectedArtifact,
    setSelectedArtifact,
    previewOpen,
    setPreviewOpen,
    selectedPreviewArtifact,
    setSelectedPreviewArtifact,
  } = useArtifacts();

  useEffect(() => {
    scrollRef.current?.scrollTo({
      top: scrollRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [activeChat?.messages.length, isTyping]);

  const handleKey = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      send(input);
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

<ChatSidebar
  chats={chats}
  activeId={activeId}
  sidebarOpen={sidebarOpen}
  mobileOpen={mobileOpen}
  setActiveId={setActiveId}
  setModel={setModel}
  setMobileOpen={setMobileOpen}
  setSidebarOpen={setSidebarOpen}
  setChats={setChats}
  newChat={newChat}
  renameChat={renameChat}
  removeChat={removeChat}
  getMessages={getMessages}
  artifacts={artifacts}
  setArtifacts={setArtifacts}
  getArtifacts={getArtifacts}
  selectedArtifact={selectedArtifact}
  
  setSelectedArtifact={setSelectedArtifact}
/>
      {/* Main area */}
      <main className="flex min-w-0 flex-1 flex-col">
      <WorkspaceHeader
  activeModel={activeModel}
  models={MODELS}
  model={model}
  setModel={setModel}
  dark={dark}
  setDark={setDark}
  activeChat={activeChat}
  clearChat={clearChat}
  setMobileOpen={setMobileOpen}
/>

        {/* Messages */}
        <div ref={scrollRef} className="flex-1 overflow-y-auto">

  {selectedArtifact && (
    <div className="mx-auto mt-4 max-w-6xl px-4">

      <h2 className="mb-3 text-lg font-semibold">
        {selectedArtifact.title}
      </h2>

      <ArtifactPreview
        code={selectedArtifact.content.code}
      />

    </div>
  )}

        {activeChat && activeChat.messages.length === 0 ? (
          <WelcomeScreen
    model={activeModel}
    suggestions={SUGGESTIONS}
    onPick={send}
/>          ) : (
            <div className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8 md:px-6">
              {activeChat?.messages.map((m, index) => (
  <div key={m.id}>

<MessageBubble
    message={m}
    models={MODELS}
    formatTime={formatTime}
/>

    {m.role === "assistant" &&
      index === activeChat.messages.length - 1 &&
      artifacts.length > 0 && (

        <ArtifactCard
          artifact={artifacts[artifacts.length - 1]}

          onPreview={() => {
            setSelectedPreviewArtifact(
                artifacts[artifacts.length - 1]
            );
        
            setPreviewOpen(true);
        }}

          onCode={() => {}}

          onCopy={() => {}}

          onExport={() => {}}
        />

    )}

  </div>
))}
              {isTyping && <TypingIndicator model={activeModel} />}
            </div>
          )}
        </div>

        <ChatInput
  model={activeModel}
  input={input}
  isTyping={isTyping}
  textareaRef={textareaRef}
  onChange={setInput}
  onSend={() => send(input)}
  onKeyDown={handleKey}
/>    
      </main>
      <PreviewDialog
        open={previewOpen}
        onOpenChange={setPreviewOpen}
        artifact={selectedPreviewArtifact}
/>
    </div>
  );
}
