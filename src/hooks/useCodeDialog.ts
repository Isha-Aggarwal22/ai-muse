import { useState } from "react";

export function useCodeDialog(){

    const [codeOpen,setCodeOpen]=useState(false);

    const [selectedCodeArtifact,setSelectedCodeArtifact]=useState<any>(null);

    return{

        codeOpen,

        setCodeOpen,

        selectedCodeArtifact,

        setSelectedCodeArtifact,

    };

}