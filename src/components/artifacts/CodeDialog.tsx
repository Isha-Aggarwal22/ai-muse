import {
    Dialog,
    DialogContent,
    DialogHeader,
    DialogTitle,
} from "@/components/ui/dialog";

interface Props {
    open: boolean;
    onOpenChange: (open: boolean) => void;
    artifact: any;
}

export default function CodeDialog({
    open,
    onOpenChange,
    artifact,
}: Props) {

    if (!artifact) return null;
    console.log(artifact.content);
    return (

        <Dialog
            open={open}
            onOpenChange={onOpenChange}
        >

            <DialogContent className="max-w-5xl h-[85vh]">
                <DialogHeader>
                    <DialogTitle>
                        {artifact.title}
                    </DialogTitle>
                </DialogHeader>
                <pre className="overflow-auto h-full rounded-lg bg-black text-white p-5 text-sm">
{
Object.entries(
    artifact.content.files
).map(([file, code]) => (

<div key={file}>
<h3 className="mb-2 font-bold text-green-400">
{file}
</h3>
<code>
{String(code)}
</code>
<br/><br/>
</div>
))
}
</pre>
            </DialogContent>
        </Dialog>
    );
}