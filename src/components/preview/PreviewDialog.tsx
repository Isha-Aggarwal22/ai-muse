import {
    Dialog,
    DialogContent,
    DialogHeader,
    DialogTitle,
  } from "@/components/ui/dialog";
  
  import PreviewPanel from "./PreviewPanel";
  
  type Props = {
    open: boolean;
    onOpenChange: (open: boolean) => void;
    artifact: any;
  };
  
  export default function PreviewDialog({
    open,
    onOpenChange,
    artifact,
  }: Props) {
    return (
      <Dialog
        open={open}
        onOpenChange={onOpenChange}
      >
        <DialogContent className="max-w-7xl h-[90vh] p-0">
  
          <DialogHeader className="px-6 pt-5">
  
            <DialogTitle>
              {artifact?.title ?? "Preview"}
            </DialogTitle>
  
          </DialogHeader>
  
          <div className="h-full overflow-hidden">
  
            {artifact && (
              <PreviewPanel
                artifact={artifact}
              />
            )}
  
          </div>
  
        </DialogContent>
      </Dialog>
    );
  }