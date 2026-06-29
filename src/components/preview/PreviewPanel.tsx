import ArtifactPreview from "@/components/artifacts/ArtifactPreview";

interface Props{
    artifact:any;
}

export default function PreviewPanel({
    artifact,
}:Props){

    if(!artifact){
        return null;
    }

    return (
        <div className="h-full overflow-auto p-4">

            <ArtifactPreview
                artifact={artifact}
            />

        </div>
    );
}