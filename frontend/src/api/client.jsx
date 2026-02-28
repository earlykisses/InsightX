import axios from "axios";

export const api = axios.create({
  baseURL: "http://localhost:8000"
});

export const sendMessage = (message) =>
  api.post("/chat", { message });