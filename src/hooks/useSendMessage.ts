import { sendMessage } from "@/api/chat/chatApi";

interface Props {
    activeId: number | null;
    model: string;
    updateActive: any;
    setInput: any;
    setIsTyping: any;

    updateChatTitle: (
        chatId: number,
        title: string
    ) => void;
    setArtifacts: any;
}

export function useSendMessage({
    activeId,
    model,
    updateActive,
    updateChatTitle,
    setInput,
    setIsTyping,
    setArtifacts,
}: Props) {

    async function send(content: string) {

        if (!content.trim()) return;
        if (!activeId) return;

        const userMessage = {
            id: crypto.randomUUID(),
            role: "user",
            content,
            timestamp: Date.now(),
        };

        updateActive((chat: any) => ({
            ...chat,
            messages: [
                ...chat.messages,
                userMessage,
            ],
        }));

        setInput("");
        setIsTyping(true);

        try {

            const data = await sendMessage(
                activeId,
                content,
                model
            );
            
            
            if (!data) {
                throw new Error("Backend returned null.");
            }
            
            if (data.title) {
                updateChatTitle(
                    activeId,
                    data.title
                );
            }

            const aiMessage = {
                id: crypto.randomUUID(),
                role: "assistant",
                content: data.response,
                model: data.model,
                timestamp: Date.now(),
                artifact: data.artifact ?? null,
            };

            updateActive((chat: any) => ({
                ...chat,
                messages: [
                    ...chat.messages,
                    aiMessage,
                ],
            }));
            if (data.artifact) {
                setArtifacts((prev: any[]) => [
                    data.artifact,
                    ...prev,
                ]);
            }
        } finally {

            setIsTyping(false);

        }
    }

    return {
        send,
    };
}