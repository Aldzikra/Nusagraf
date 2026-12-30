import { useQuery } from "@tanstack/react-query";
import { useEffect, useMemo, useRef, useState } from "react";
import ForceGraph, {
  type ForceGraphMethods,
  type NodeObject,
} from "react-force-graph-2d";
import { fetchPeta } from "./api";

const HEIGHT = 500;
const PADDING = 50;
const EDGE = 24;

// menahan pusat kamera supaya tidak keluar dari area
const keepInside = (
  center: number,
  [low, high]: [number, number],
  half: number,
) => {
  const min = low + half;
  const max = high - half;
  return min > max ? (low + high) / 2 : Math.min(Math.max(center, min), max);
};

const PetaGraph = ({ workspaceId }: { workspaceId: string }) => {
  const box = useRef<HTMLDivElement>(null);
  const camera = useRef<ForceGraphMethods | undefined>(undefined);
  const area = useRef<{ x: [number, number]; y: [number, number] } | null>(
    null,
  );
  const [width, setWidth] = useState(0);
  const [minZoom, setMinZoom] = useState(0.1);

  const { data, isPending, error } = useQuery({
    queryKey: ["workspaces", workspaceId, "peta"],
    queryFn: () => fetchPeta(workspaceId),
    staleTime: Infinity,
    retry: false,
  });

  // ForceGraph mengubah isi data yang diterimanya, jadi kita beri salinan
  const graph = useMemo(() => data && structuredClone(data), [data]);

  useEffect(() => {
    const element = box.current;
    if (!element) return;

    setWidth(element.clientWidth);

    const stopScroll = (e: WheelEvent) => e.preventDefault();
    element.addEventListener("wheel", stopScroll, { passive: false });
    return () => element.removeEventListener("wheel", stopScroll);
  }, [graph]);

  // sekali saja, setelah posisi node tenang: paskan graf di tengah dan catat areanya
  const fitOnce = () => {
    const bounds = camera.current?.getGraphBbox();
    if (!camera.current || !bounds || area.current) return;

    const zoom = Math.min(
      (width - 2 * PADDING) / (bounds.x[1] - bounds.x[0]),
      (HEIGHT - 2 * PADDING) / (bounds.y[1] - bounds.y[0]),
    );
    const centerX = (bounds.x[0] + bounds.x[1]) / 2;
    const centerY = (bounds.y[0] + bounds.y[1]) / 2;
    const halfX = width / 2 / zoom;
    const halfY = HEIGHT / 2 / zoom;
    area.current = {
      x: [centerX - halfX, centerX + halfX],
      y: [centerY - halfY, centerY + halfY],
    };
    camera.current.centerAt(centerX, centerY);
    camera.current.zoom(zoom);
    setMinZoom(zoom);
  };

  // setiap selesai menggeser atau zoom: kembalikan kalau keluar dari area
  const stayInside = () => {
    if (!camera.current || !area.current) return;

    const zoom = camera.current.zoom();
    const { x, y } = camera.current.centerAt();
    const nextX = keepInside(x, area.current.x, width / 2 / zoom);
    const nextY = keepInside(y, area.current.y, HEIGHT / 2 / zoom);
    if (Math.abs(nextX - x) > 1 || Math.abs(nextY - y) > 1) {
      camera.current.centerAt(nextX, nextY);
    }
  };

  // selama node ditarik: tahan di dalam kotak yang terlihat, lalu biarkan diam di sana
  const holdNode = (node: NodeObject) => {
    if (!camera.current) return;
    const topLeft = camera.current.screen2GraphCoords(EDGE, EDGE);
    const bottomRight = camera.current.screen2GraphCoords(
      width - EDGE,
      HEIGHT - EDGE,
    );
    node.x = Math.min(Math.max(node.x ?? 0, topLeft.x), bottomRight.x);
    node.y = Math.min(Math.max(node.y ?? 0, topLeft.y), bottomRight.y);
    node.fx = node.x;
    node.fy = node.y;
  };

  // tetangga yang ikut terdorong juga ditahan di dalam area
  const holdNeighbors = () => {
    if (!area.current) return;
    const { x, y } = area.current;
    const edge = EDGE / minZoom;
    for (const node of (graph?.nodes ?? []) as NodeObject[]) {
      node.x = Math.min(Math.max(node.x ?? 0, x[0] + edge), x[1] - edge);
      node.y = Math.min(Math.max(node.y ?? 0, y[0] + edge), y[1] - edge);
    }
  };

  if (isPending)
    return <p className="text-sm text-slate-500">Memuat peta...</p>;
  if (error)
    return (
      <p className="text-sm text-slate-500">
        Peta belum tersedia untuk workspace ini.
      </p>
    );

  return (
    <section className="space-y-3">
      <h2 className="text-lg font-bold">Peta topik</h2>
      <p className="text-sm text-slate-500">
        Titik merah adalah topik, titik abu-abu adalah paper. Arahkan kursor
        untuk melihat judulnya.
      </p>
      <div
        ref={box}
        className="h-125 overflow-hidden rounded-lg border border-slate-200 bg-white"
      >
        {width > 0 && (
          <ForceGraph
            ref={camera}
            graphData={graph}
            width={width}
            height={HEIGHT}
            minZoom={minZoom}
            maxZoom={6}
            warmupTicks={100}
            cooldownTicks={100}
            onEngineTick={holdNeighbors}
            onEngineStop={fitOnce}
            onZoomEnd={stayInside}
            onNodeDrag={holdNode}
            onNodeDragEnd={holdNode}
            nodeLabel="label"
            nodeVal={(node) => (node.type === "Topic" ? 4 : 1)}
            nodeColor={(node) =>
              node.type === "Topic" ? "#d81b27" : "#94a3b8"
            }
            linkColor={() => "#e2e8f0"}
            nodeCanvasObjectMode={(node) =>
              node.type === "Topic" ? "after" : undefined
            }
            nodeCanvasObject={(node, ctx, scale) => {
              ctx.font = `${12 / scale}px "Plus Jakarta Sans Variable", sans-serif`;
              ctx.textAlign = "center";
              ctx.fillStyle = "#0f172a";
              ctx.fillText(
                node.label,
                node.x ?? 0,
                (node.y ?? 0) + 10 + 10 / scale,
              );
            }}
          />
        )}
      </div>
    </section>
  );
};

export default PetaGraph;
