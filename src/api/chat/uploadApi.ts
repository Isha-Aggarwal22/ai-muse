const API_URL = "http://localhost:8000";

export async function uploadDocument(
    chatId: number,
    file: File
) {

    const formData = new FormData();

    formData.append(
        "chat_id",
        String(chatId)
    );

    formData.append(
        "file",
        file
    );

    const response = await fetch(
        `${API_URL}/documents/upload`,
        {
            method: "POST",
            body: formData,
        }
    );

    if (!response.ok) {
        throw new Error("Upload failed");
    }

    return response.json();
}