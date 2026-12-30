import { postJSON, request } from "../../shared/api";

export interface Workspace {
  id: string;
  topic: string;
  created_at: string;
}

export interface Progress {
  status: "preparing" | "analyzing" | "ready" | "failed";
  papers: number;
  extracted: number;
}

export const fetchWorkspaces = () => request<Workspace[]>("/workspaces");

export const fetchProgress = (id: string) =>
  request<Progress>(`/workspaces/${id}`);

export const createWorkspace = (topic: string) =>
  postJSON<Workspace>("/workspaces", { topic });

export const retryWorkspace = (id: string) =>
  postJSON<unknown>(`/workspaces/${id}/retry`, {});
