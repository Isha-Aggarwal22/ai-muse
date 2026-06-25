import {
    Sparkles,
    Plus,
    MessageSquare,
    PencilLine,
    Trash2,
    PanelLeft,
    PanelLeftClose,
  } from "lucide-react";
  import React from "react";
  import { cn } from "@/lib/utils";

type ChatSidebarProps = {
    chats: any[]
    artifacts: any[]
    activeId: number | null
    sidebarOpen: boolean
    mobileOpen: boolean
    setArtifacts: any
    getArtifacts: (id: number) => Promise<any>
    selectedArtifact: any
    setSelectedArtifact: any
    setActiveId: (id: number) => void
    setModel: any
    setMobileOpen: (value: boolean) => void
    setSidebarOpen: (value: any) => void
    setChats: (value: any) => void
  
    newChat: () => void
    renameChat: (id: number, title: string) => void
    removeChat: (id: number) => void
  
    getMessages: (id: number) => Promise<any>
  }
  export default function ChatSidebar({
    chats,
    artifacts,
    activeId,
    sidebarOpen,
    mobileOpen,
    setArtifacts,
    getArtifacts,
    setActiveId,
    selectedArtifact,
    setSelectedArtifact,
    setModel,
    setMobileOpen,
    setSidebarOpen,
    setChats,
    newChat,
    renameChat,
    removeChat,
    getMessages,
  }: ChatSidebarProps)  {
    return (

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
            setSidebarOpen((s: boolean) => !s);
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
                    const artifacts = await getArtifacts(c.id);
                    setArtifacts(artifacts);

                    const artifactData =
                      await getArtifacts(c.id);
                    
                    setArtifacts(artifactData);
                    
                    console.log(
                      "Artifacts:",
                      artifactData
                    );
              
                  setChats((prev: any[])=>
                    prev.map((chat: any) =>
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
      {sidebarOpen && artifacts.length > 0 && (
  <div className="border-t border-sidebar-border mt-3 pt-3 px-2">

    <p className="text-xs font-medium uppercase tracking-wider text-sidebar-foreground/50 mb-2">
      Artifacts
    </p>

    <div className="flex flex-col gap-1">

      {artifacts.map((artifact: any) => (

        <button
          key={artifact.id}
          onClick={() =>
            setSelectedArtifact(artifact)
          }
          className="flex items-center gap-2 rounded-lg px-3 py-2 text-left text-sm hover:bg-sidebar-accent/60"
        >
          📄

          <span className="truncate">
            {artifact.title}
          </span>

        </button>

      ))}

    </div>

  </div>
)}
    </aside>
    )
 }
     
