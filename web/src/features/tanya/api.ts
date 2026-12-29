import { postJSON } from "../../shared/api";

export interface TanyaSource {
  id: string;
  title: string;
  year: number;
  abstract: string;
  doi: string;
}

export interface TanyaData {
  answer: string;
  sources: TanyaSource[];
}

interface TanyaResponse {
  data: TanyaData;
}

export const askWorkspace = (question: string, workspaceId: string) =>
  postJSON<TanyaData>("/tanya", { question, workspace_id: workspaceId });

const API_BASE = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

export async function fetchTanya(question: string): Promise<TanyaData> {
  const res = await fetch(`${API_BASE}/api/tanya`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question: question.trim() }),
  });

  const json = await res.json().catch(() => null);

  if (!res.ok) {
    throw new Error(json?.error ?? `Request gagal (${res.status})`);
  }

  return (json as TanyaResponse).data;
}
