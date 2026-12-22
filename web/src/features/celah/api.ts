export interface CelahPaper {
  id: string;
  title: string;
  year: number;
  abstract: string;
  doi: string;
  language: string;
}

export interface CelahData {
  topic: string;
  paper_count: number;
  papers: CelahPaper[];
  analysis: string;
}

interface CelahResponse {
  data: CelahData;
}

const API_BASE = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

export async function fetchCelah(topic: string): Promise<CelahData> {
  const res = await fetch(
    `${API_BASE}/api/celah?topic=${encodeURIComponent(topic.trim())}`,
  );

  const json = await res.json().catch(() => null);

  if (!res.ok) {
    throw new Error(json?.error ?? `Request gagal (${res.status})`);
  }

  return (json as CelahResponse).data;
}
