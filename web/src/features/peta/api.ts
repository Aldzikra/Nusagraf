import { request } from "../../shared/api";

export interface GraphNode {
  id: string;
  label: string;
  type: string;
}

export interface GraphEdge {
  source: string;
  target: string;
  type: string;
}

export interface GraphData {
  nodes: GraphNode[];
  links: GraphEdge[];
}

export async function fetchPeta(workspaceId: string): Promise<GraphData> {
  const graph = await request<{ nodes: GraphNode[]; edges: GraphEdge[] }>(
    `/workspaces/${workspaceId}/peta`,
  );
  return { nodes: graph.nodes, links: graph.edges };
}
