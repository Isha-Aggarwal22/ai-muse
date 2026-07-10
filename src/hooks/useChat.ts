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
  artifact?: any;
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
      console.log("Loading chats...");
  
      const data = await getChats();
  
      console.log("Chats:", data);
  
      setChats(
        data.map((chat: any) => ({
          ...chat,
          messages: [],
        }))
      );
  
    } catch (err) {
      console.error("Load Chats Error:", err);
    }
  }

  const updateActive = useCallback(
    (updater: (chat: Chat) => Chat) => {
      setChats(prev => {
        console.log("BEFORE:", prev);
  
        const updatedChats = prev.map(chat =>
          chat.id === activeId ? updater(chat) : chat
        );
  
        console.log("AFTER:", updatedChats);
  
        const activeChat = updatedChats.find(
          chat => chat.id === activeId
        );
  
        if (!activeChat) {
          return updatedChats;
        }
  
        return [
          activeChat,
          ...updatedChats.filter(
            chat => chat.id !== activeId
          ),
        ];
      });
    },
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
    function updateChatTitle(
        chatId: number,
        title: string
      ) {
        setChats(prev =>
          prev.map(chat =>
            chat.id === chatId
              ? {
                  ...chat,
                  title,
                }
              : chat
          )
        );
      }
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
    updateChatTitle,
    loadChats,
  };
}
