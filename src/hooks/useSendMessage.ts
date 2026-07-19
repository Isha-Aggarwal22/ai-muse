import { sendMessage } from "@/api/chat/chatApi";
import { useRef } from "react";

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
    const abortController = useRef<AbortController | null>(null);
    const wasStopped = useRef(false);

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
            wasStopped.current = false;
            abortController.current = new AbortController();
            const data = await sendMessage(
                activeId,
                content,
                model,
                abortController.current.signal
            );
            if (wasStopped.current) {
                return;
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
                artifact: data.artifact,
            };
    

            updateActive((chat: any) => ({
                ...chat,
                messages: [
                    ...chat.messages,
                    aiMessage,
                ],
            }));

        }
        catch (err: any) {
            if (err.name !== "AbortError") {
                console.error(err);
            }
        }
        finally {
            setIsTyping(false);
        }
    }

    const stopGenerating = () => {
        wasStopped.current = true;
        abortController.current?.abort();
    };
    
    return {
        send,
        stopGenerating,
    };
}