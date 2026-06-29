const API_URL = "http://localhost:8000";

async function request(path: string, options?: RequestInit) {
  const response = await fetch(`${API_URL}${path}`, options);

  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }

  return response.json();
}

export function createMessage(
  chatId: number,
  role: string,
  content: string
) {
  return request("/chats/messages", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      chat_id: chatId,
      role,
      content,
    }),
  });
}

export function getMessages(chatId: number) {
  return request(`/chats/${chatId}/messages`);
}