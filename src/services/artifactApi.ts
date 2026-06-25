const API_URL = "http://localhost:8000";

export async function getArtifacts(chatId: number) {
  const response = await fetch(
    `${API_URL}/artifacts/chat/${chatId}`
  );

  return response.json();
}