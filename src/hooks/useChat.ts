import { useCallback, useEffect, useState } from "react";

import {
  getChats,
  createChat,
  updateChat,
  deleteChat,
} from "@/api/chat/chatApi";

export interface Message {
  id: number | string;
  role: "user" | "assistant";
  content: any;
  model?: "openai" | "gemini" | "claude";
  timestamp: number;
}

export interface Chat {
  id: number;
  title: string;
  messages: Message[];
  model: "openai" | "gemini" | "claude";
}

export function useChat(
  model: "openai" | "gemini" | "claude"
) {

  const [chats, setChats] =
    useState<Chat[]>([]);

  const [activeId, setActiveId] =
    useState<number | null>(null);

  useEffect(() => {
    loadChats();
  }, []);

  useEffect(() => {
    if (!activeId && chats[0]) {
      setActiveId(chats[0].id);
    }
  }, [activeId, chats]);

  async function loadChats() {
    try {

      const data = await getChats();

      setChats(
        data.map((chat: any) => ({
          ...chat,
          messages: [],
        }))
      );

    } catch (err) {
      console.error(err);
    }
  }

  const updateActive = useCallback(

    (updater: (chat: Chat) => Chat) => {

      setChats(prev =>
        prev.map(chat =>
          chat.id === activeId
            ? updater(chat)
            : chat
        )
      );    },
    [activeId]
  );

  async function newChat() {
    try {
      const chat =
        await createChat(
          "New Chat",
          model
        );
      const newDbChat = {
       ...chat,
       messages: [],
      };
      setChats(prev => [
        newDbChat,
        ...prev,
      ]);
      setActiveId(chat.id);
    }
    catch (err) {
      console.error(err);
    }
  }
  async function renameChat(
    chatId: number,
    currentTitle: string
  ) {
    const title = prompt(
      "Enter new chat name",
      currentTitle
    );
    if (!title) return;
    await updateChat(
      chatId,
      title
    );
    setChats(prev =>
      prev.map(chat =>
        chat.id === chatId
          ? {
              ...chat,
              title,
            }
          : chat
      )    );  }

  async function removeChat(
    chatId: number
  ) {
    if (
      !window.confirm(
        "Delete this chat?"
      )
    ) return;
    await deleteChat(chatId);
    setChats(prev =>
      prev.filter(
        chat =>
          chat.id !== chatId
      )
    );
    if (
      activeId === chatId
    ) {
      setActiveId(null);
    }  }

  function clearChat() {
    updateActive(chat => ({
      ...chat,
      messages: [],
      title: "New Chat",
    }));
  }
  const activeChat =
    chats.find(
      chat =>
        chat.id === activeId
    ) ??

   chats[0];
  return {
    chats,
    setChats,
    activeChat,
    activeId,
    setActiveId,
    newChat,
    renameChat,
    removeChat,
    clearChat,
    updateActive,
    loadChats,
  };
}
async function sendMessage(
    message:string,
    model:string
){
}