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
    setArtifacts: React.Dispatch<React.SetStateAction<any[]>>;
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
                model,
                timestamp: Date.now(),
                artifact: data.artifact,
            };
    

            updateActive((chat: any) => ({
                ...chat,
                messages: [
                    ...chat.messages,
                    aiMessage,
                ],
            }));

        } finally {

            setIsTyping(false);

        }
    }

    return {
        send,
    };
}