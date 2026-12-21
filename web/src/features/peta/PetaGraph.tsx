import { useEffect, useState } from "react";
import type { GraphData } from "react-force-graph-2d";
import ForceGraph from "react-force-graph-2d";
import { fetchPeta, type GraphNode } from "./api";

const PetaGraph = () => {
  const [data, setData] = useState<GraphData | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchPeta(50)
      .then(setData)
      .catch((err) => setError(err.message));
  }, []);

  if (error) return <p>Gagal memuat peta: {error}</p>;
  if (!data) return <p>Memuat Graph...</p>;

  return (
    <div className="w-full h-125 overflow-hidden border rounded">
      <ForceGraph
        graphData={data}
        nodeLabel={(n) => `${(n as GraphNode).type}: ${(n as GraphNode).label}`}
        nodeColor={(n) =>
          (n as GraphNode).type === "Paper" ? "#ef6b4d" : "#f4b6c2"
        }
        linkLabel={(l) => (l as { type: string }).type}
        linkDirectionalArrowLength={4}
        linkDirectionalArrowRelPos={1}
      />
    </div>
  );
};

export default PetaGraph;
