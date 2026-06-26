import axios from "axios";

const API_BASE_URL = "http://localhost:8000";

export async function startPreview(project: any) {
  const response = await axios.post(
    `${API_BASE_URL}/preview/start`,
    project
  );

  return response.data;
}