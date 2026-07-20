import { createFileRoute } from "@tanstack/react-router";
import { useState, useRef, useEffect } from "react";
import ArtifactCard from "@/components/artifacts/ArtifactCard";
import PreviewDialog from "@/components/preview/PreviewDialog";
import WorkspaceHeader from "@/components/layout/WorkspaceHeader";
import { useArtifacts } from "@/hooks/useArtifacts";
import WelcomeScreen from "@/components/chat/WelcomeScreen";
import TypingIndicator from "@/components/chat/TypingIndicator";
import MessageBubble from "@/components/chat/MessageBubble";
import { cn } from "@/lib/utils";
import { useChat } from "@/hooks/useChat";
import { getMessages } from "@/api/chat/messageApi";
import { useSendMessage } from "@/hooks/useSendMessage";
import ChatSidebar from "@/components/chat/ChatSidebar";
import ChatInput from "@/components/chat/ChatInput";
import CodeDialog from "@/components/artifacts/CodeDialog";
import { useCodeDialog } from "@/hooks/useCodeDialog";
import JSZip from "jszip";
import FileSaver from "file-saver";
import SplashScreen from "@/components/SplashScreen";
import LoginScreen from "@/components/LoginScreen";
import type { ModelId } from "@/types/model";
import { MODELS } from "@/constants/models";
import { API_BASE_URL } from "@/config/api";
import { getCurrentUser } from "@/lib/authApi";
import { uploadDocument } from "@/api/document/documentApi";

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
    links: [
      {
        rel: "stylesheet",
        href: "https://fonts.googleapis.com/css2?family=Space+Grotesk&family=DM+Sans&family=Syne&family=Plus+Jakarta+Sans&family=Sora&family=Manrope&family=Outfit&family=Figtree&display=swap",
      },
    ],
  }),
  component: ChatApp,
});
const SUGGESTIONS = [
  { title: "Explain LangChain", subtitle: "What it is & why it matters" },
  { title: "What is FastAPI?", subtitle: "A quick technical overview" },
  { title: "Binary search in Python", subtitle: "Write a clean function" },
  { title: "Retrieval Augmented Generation", subtitle: "Explain how RAG works" },
  { title: "React vs Next.js", subtitle: "Compare the two frameworks" },
  { title: "Machine Learning simply", subtitle: "Explain like I'm new" },
];

function formatTime(ts: number) {
  return new Date(ts).toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit",
  });
}

function ChatApp() {
  const [showSplash, setShowSplash] = useState(true);
  const [isLoggedIn, setIsLoggedIn] = useState(false);

  useEffect(() => {
    async function initializeApp() {
      const token = localStorage.getItem("access_token");
  
      if (!token) {
        setIsLoggedIn(false);
        setShowSplash(false);
        return;
      }
  
      try {
        await getCurrentUser();
        setIsLoggedIn(true);
      } catch {
        localStorage.removeItem("access_token");
        localStorage.removeItem("user");
        setIsLoggedIn(false);
      } finally {
        setShowSplash(false);
      }
    }
  
    initializeApp();
  }, []);
  const [dark, setDark] = useState(true);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [model, setModel] = useState<ModelId>("openai");
  const [input, setInput] = useState("");
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [isTyping, setIsTyping] = useState(false);

  const [totalTokens, setTotalTokens] = useState(0);

  // WelcomeScreen ke quick action buttons ke liye
  // Sirf input fill karega, message send nahi karega
  const handleFill = (prompt: string) => {
    setInput(prompt);

    // Cursor ko end me le jao
    requestAnimationFrame(() => {
      textareaRef.current?.focus();
      const len = prompt.length;
      textareaRef.current?.setSelectionRange(len, len);
    });
  };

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
    updateChatTitle,
  } = useChat(model);

  const { send , stopGenerating} = useSendMessage({
    activeId,
    model,
    updateActive,
    updateChatTitle,
    setInput,
    setIsTyping,
    setArtifacts,
  });

  const scrollRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  const {
    codeOpen,
    setCodeOpen,
    selectedCodeArtifact,
    setSelectedCodeArtifact,
  } = useCodeDialog();
  useEffect(() => {
    document.documentElement.classList.toggle("dark", dark);
  }, [dark]);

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
  const handleFileSelect = async (file: File) => {
    if (!activeId) {
      alert("Please create or select a chat first.");
      return;
    }
  
    try {
      setIsUploading(true);
  
      await uploadDocument(activeId, file);
  
      setSelectedFile(file);
  
      alert("Document indexed successfully.");
    
    }
    catch (err: any) {
      console.error(err);
  
      if (err.response) {
          console.log(err.response.data);
          alert(JSON.stringify(err.response.data));
      } else {
          alert(err.message);
      }
  } 
    finally {
      setIsUploading(false);
    }
  };
  const handleRemoveFile = () => {
    setSelectedFile(null);
  };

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

  useEffect(() => {
    if (!activeId) return;
    const chatId = activeId;


    

    async function loadConversation() {
      try {
        const messages = await getMessages(chatId);
        const artifacts = messages.filter((m: any) => m.artifact).map((m: any) => m.artifact);
        setArtifacts(artifacts);

        setChats((prev) =>
          prev.map((chat) =>
            chat.id === chatId
              ? {
                  ...chat,
                  messages: messages.map((m: any) => ({
                    id: m.id,
                    role: m.role,
                    content: m.content,
                    artifact: m.artifact,
                    timestamp: Date.now(),
                  })),
                }
              : chat
          )
        );
      } catch (err) {
        console.error(err);
      }
    }

    loadConversation();
  }, [activeId]);
  
    useEffect(() => {
    if (!activeId) return;
  
    fetch(
      `${API_BASE_URL}/chats/${activeId}/tokens`
  )
      .then((res) => res.json())
      .then((data) => {
        setTotalTokens(data.total_tokens || 0);
      })
      .catch((err) => console.error("Token fetch error:", err));
  }, [activeId]);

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
  if (showSplash) {
    return <SplashScreen onDone={() => {}} />;
  }
  if (!isLoggedIn) return <LoginScreen onLogin={() => setIsLoggedIn(true)} />;  

  return (
    <>
      <canvas ref={canvasRef} className="fixed inset-0 pointer-events-none opacity-40 z-0" />
      <div className="fixed inset-0 pointer-events-none overflow-hidden z-0">
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl" />
        <div className="absolute bottom-1/4 right-1/4 w-80 h-80 bg-indigo-500/10 rounded-full blur-3xl" />
      </div>

      <div className="flex h-screen w-full overflow-hidden bg-background text-foreground">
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
          newChat={newChat}
          renameChat={renameChat}
          artifacts={artifacts}
          removeChat={removeChat}
          setSelectedArtifact={setSelectedPreviewArtifact}
          setPreviewOpen={setPreviewOpen}
          totalTokens={totalTokens}
          estimatedCost={(totalTokens * 0.000002).toFixed(4)}
        />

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

          <div ref={scrollRef} className="flex-1 overflow-y-auto">
            {activeChat && activeChat.messages.length === 0 ? (
              <WelcomeScreen
              model={activeModel}
              suggestions={SUGGESTIONS}
              onPick={send}
              onFill={handleFill}
            />
            ) : (
              <div className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-8 md:px-6">
                {activeChat?.messages.map((m) => (
                  <div key={m.id} id={`message-${m.id}`}>
                    <MessageBubble
                      message={m}
                      models={MODELS}
                      formatTime={formatTime}
                      onSelectOption={(option) => send(option)}
                    />

                    {m.role === "assistant" && m.artifact && (
                      <ArtifactCard
                        artifact={m.artifact}
                        onPreview={() => {
                          setSelectedPreviewArtifact(m.artifact);
                          setPreviewOpen(true);
                        }}
                        onCode={() => {
                          setSelectedCodeArtifact(m.artifact);
                          setCodeOpen(true);
                        }}
                        onCopy={async () => {
                          const files = m.artifact.content?.files ?? {};
                          const text = Object.entries(files)
                            .map(([name, code]) => `// ${name}\n\n${code}`)
                            .join("\n\n========================\n\n");
                          await navigator.clipboard.writeText(text);
                          alert("Code copied!");
                        }}
                        onExport={async () => {
                          const zip = new JSZip();
                          const files = m.artifact.content?.files ?? {};
                          Object.entries(files).forEach(([name, code]) => {
                            zip.file(name, code as string);
                          });
                          const blob = await zip.generateAsync({ type: "blob" });
                          FileSaver.saveAs(blob, `${m.artifact.title}.zip`);
                        }}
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
            onStop={stopGenerating}
            onKeyDown={handleKey}
            selectedFile={selectedFile}
            isUploading={isUploading}
            onFileSelect={handleFileSelect}
            onRemoveFile={handleRemoveFile}
          />
        </main>

        <PreviewDialog open={previewOpen} onOpenChange={setPreviewOpen} artifact={selectedPreviewArtifact} />

        <CodeDialog open={codeOpen} onOpenChange={setCodeOpen} artifact={selectedCodeArtifact} />
      </div>
    </>
  );
}