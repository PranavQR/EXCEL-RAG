
import axios from "axios";

const api = axios.create({
  baseURL: "/api",
  headers: {
    "Content-Type": "application/json",
  },
  timeout: 120000,
});

export const sendChatMessage = async (question) => {
  try {
    const response = await api.post("/chat", {
      question: question,
    });

    return response.data;
  } catch (error) {
    console.error("Chat API Error:", error);

    if (error.response) {
      throw new Error(
        error.response.data?.detail ||
        `Server error: ${error.response.status}`
      );
    }

    if (error.code === "ECONNABORTED") {
      throw new Error("The request timed out. Please try again.");
    }

    throw new Error(
      "Unable to connect to the backend. Please check whether FastAPI is running."
    );
  }
};

export default api;
