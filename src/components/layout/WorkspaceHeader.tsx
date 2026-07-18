import {
    Check,
    ChevronDown,
    Menu,
    Moon,
    Sun,
    Trash2,
  } from "lucide-react";
  
  import {
    DropdownMenu,
    DropdownMenuContent,
    DropdownMenuItem,
    DropdownMenuTrigger,
  } from "@/components/ui/dropdown-menu";
  
  import { Button } from "@/components/ui/button";
  import { cn } from "@/lib/utils";
  import { LogOut } from "lucide-react";
  
  interface Props {
    activeModel: any;
    models: any;
  
    model: string;
    setModel: (model: any) => void;
  
    dark: boolean;
    setDark: React.Dispatch<React.SetStateAction<boolean>>;
  
    activeChat: any;
  
    clearChat: () => void;
  
    setMobileOpen: React.Dispatch<React.SetStateAction<boolean>>;
  }
  
  export default function WorkspaceHeader({
    activeModel,
    models,
    model,
    setModel,
    dark,
    setDark,
    activeChat,
    clearChat,
    setMobileOpen,
  }: Props) {
    const handleLogout = () => {
      localStorage.removeItem("access_token");
      localStorage.removeItem("user");
    
      window.location.reload();
    };
    return (
      <header className="flex h-14 items-center justify-between gap-2 border-b border-border bg-background/60 px-3 backdrop-blur-md md:px-6">
        <div className="flex min-w-0 items-center gap-2">
  
          <button
            className="rounded-md p-2 hover:bg-accent md:hidden"
            onClick={() => setMobileOpen(true)}
          >
            <Menu className="h-5 w-5" />
          </button>
  
          <DropdownMenu>
  
            <DropdownMenuTrigger asChild>
  
              <button className="flex items-center gap-2 rounded-lg border border-border bg-card px-3 py-1.5 text-sm font-medium shadow-sm">
  
                <span
                  className={cn(
                    "h-2 w-2 rounded-full",
                    activeModel.dot
                  )}
                />
  
                <span>{activeModel.name}</span>
  
                <ChevronDown className="h-3.5 w-3.5 opacity-60" />
  
              </button>
  
            </DropdownMenuTrigger>
  
            <DropdownMenuContent
              align="start"
              className="w-64"
            >
  
              {Object.values(models).map((m: any) => (
  
                <DropdownMenuItem
                  key={m.id}
                  onClick={() => setModel(m.id)}
                >
  
                  <span
                    className={cn(
                      "mr-3 h-2 w-2 rounded-full",
                      m.dot
                    )}
                  />
  
                  <div className="flex-1">
  
                    <div className="flex items-center gap-2">
  
                      {m.name}
  
                      {m.id === model && (
                        <Check className="h-3.5 w-3.5" />
                      )}
  
                    </div>
  
                    <p className="text-xs text-muted-foreground">
  
                      {m.tagline}
  
                    </p>
  
                  </div>
  
                </DropdownMenuItem>
  
              ))}
  
            </DropdownMenuContent>
  
          </DropdownMenu>
  
          <span
            className={cn(
              "hidden rounded-full border px-2 py-0.5 text-xs font-medium sm:inline-flex",
              activeModel.accent
            )}
          >
            {activeModel.glyph}
          </span>
  
          <h1 className="ml-2 hidden truncate text-sm font-medium text-muted-foreground md:block">
            {activeChat?.title ?? "New Chat"}
          </h1>
  
        </div>
  
        <div className="flex items-center gap-1">
  
          {activeChat &&
            activeChat.messages.length > 0 && (
              <Button
                variant="ghost"
                size="sm"
                onClick={clearChat}
                className="hidden sm:inline-flex"
              >
                <Trash2 className="mr-2 h-4 w-4" />
                Clear
              </Button>
            )}
  
          <button
            onClick={() =>
              setDark((d) => !d)
            }
            className="rounded-md p-2 hover:bg-accent"
          >
            {dark ? (
              <Sun className="h-4 w-4" />
            ) : (
              <Moon className="h-4 w-4" />
            )}
          </button>
          <Button
            variant="ghost"
            size="icon"
            onClick={handleLogout}
          >
            <LogOut className="h-4 w-4" />
          </Button>
  
        </div>
  
      </header>
    );
  }