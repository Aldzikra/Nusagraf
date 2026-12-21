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

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

export async function fetchPeta(limit = 50): Promise<GraphData> {
  const res = await fetch(`${API_BASE}/peta?limit=${limit}`);
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}`);
  }

  const json: { data: { nodes: GraphNode[]; edges: GraphEdge[] } } =
    await res.json();

  return {
    nodes: json.data.nodes,
    links: json.data.edges,
  };
}
