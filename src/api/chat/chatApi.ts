const API_URL = "http://localhost:8000";

export async function getChats() {
  const response = await fetch(
    `${API_URL}/chats`
  );

  return response.json();
}

export async function createChat(
  title: string,
  model: string
) {
  const response = await fetch(
    `${API_URL}/chats`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        title,
        model,
      }),
    }
  );

  return response.json();
}

export async function updateChat(
    chatId: number,
    title: string
  ) {
    const response = await fetch(
      `${API_URL}/chats/${chatId}`,
      {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          title,
        }),
      }
    );
  
    return response.json();
  }
  
  export async function deleteChat(
    chatId: number
  ) {
    const response = await fetch(
      `${API_URL}/chats/${chatId}`,
      {
        method: "DELETE",
      }
    );
  
    return response.json();
  }
  export async function sendMessage(
    chatId: number,
    message: string,
    model: string
  ) {
    const response = await fetch(
      `${API_URL}/chats/conversation`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          chat_id: chatId,
          message,
          model,
        }),
      }
    );
  
    if (!response.ok) {
      throw new Error("Failed to send message");
    }
  
    const data = await response.json();

    return data;
  }