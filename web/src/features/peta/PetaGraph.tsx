import { useQuery } from "@tanstack/react-query";
import { useEffect, useMemo, useRef, useState } from "react";
import ForceGraph, { type ForceGraphMethods } from "react-force-graph-2d";
import { fetchPeta } from "./api";

const HEIGHT = 500;
const PADDING = 50;

// menahan pusat kamera supaya tidak keluar dari graf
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
  const fitted = useRef(false);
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

  // sekali saja, setelah posisi node tenang: paskan seluruh graf di tengah
  const fitOnce = () => {
    const bounds = camera.current?.getGraphBbox();
    if (!camera.current || !bounds || fitted.current) return;
    fitted.current = true;

    const zoom = Math.min(
      (width - 2 * PADDING) / (bounds.x[1] - bounds.x[0]),
      (HEIGHT - 2 * PADDING) / (bounds.y[1] - bounds.y[0]),
    );
    camera.current.centerAt(
      (bounds.x[0] + bounds.x[1]) / 2,
      (bounds.y[0] + bounds.y[1]) / 2,
    );
    camera.current.zoom(zoom);
    setMinZoom(zoom);
  };

  // setiap selesai menggeser atau zoom: kembalikan kalau keluar dari graf
  const stayInside = () => {
    const bounds = camera.current?.getGraphBbox();
    if (!camera.current || !bounds || !fitted.current) return;

    const zoom = camera.current.zoom();
    const { x, y } = camera.current.centerAt();
    const nextX = keepInside(x, bounds.x, (width / 2 - PADDING) / zoom);
    const nextY = keepInside(y, bounds.y, (HEIGHT / 2 - PADDING) / zoom);
    if (Math.abs(nextX - x) > 1 || Math.abs(nextY - y) > 1) {
      camera.current.centerAt(nextX, nextY);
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
            onEngineStop={fitOnce}
            onZoomEnd={stayInside}
            onNodeDragEnd={(node) => {
              node.fx = node.x;
              node.fy = node.y;
            }}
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
