const API_URL = "http://localhost:8000";

export async function createMessage(
  chatId: number,
  role: string,
  content: string
) {
  const response = await fetch(
    `${API_URL}/chats/messages`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        chat_id: chatId,
        role,
        content,
      }),
    }
  );

  return response.json();
}

export async function getMessages(
  chatId: number
) {
  const response = await fetch(
    `${API_URL}/chats/${chatId}/messages`
  );

  return response.json();
}