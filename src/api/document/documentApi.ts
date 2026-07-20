import axios from "axios";

const API_URL = "http://localhost:8000";

export async function uploadDocument(
  chatId: number,
  file: File
) {
  const formData = new FormData();

  formData.append("chat_id", String(chatId));
  formData.append("file", file);

  const response = await axios.post(
    `${API_URL}/documents/upload`,
    formData
  );

  return response.data;
}