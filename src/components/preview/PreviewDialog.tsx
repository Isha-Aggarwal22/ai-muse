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
      <DialogContent
        className="max-w-7xl h-[90vh] p-0 flex flex-col"
      >
        <DialogHeader className="px-6 py-4 border-b">
          <DialogTitle>
            {artifact?.title ?? "Preview"}
          </DialogTitle>
        </DialogHeader>

        <div className="flex-1 overflow-hidden">
          {artifact && (
            <PreviewPanel artifact={artifact} />
          )}
        </div>
      </DialogContent>
    </Dialog>
  );
}