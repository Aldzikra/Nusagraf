import { useQuery } from "@tanstack/react-query";
import { fetchProgress, type Progress, type Workspace } from "./api";
import { Link } from "react-router";

const isDone = (progress?: Progress) =>
  progress?.status === "ready" || progress?.status === "failed";

const describe = (progress: Progress) => {
  switch (progress.status) {
    case "preparing":
      return progress.papers === 0
        ? "Mengumpulkan paper..."
        : `Membaca paper: ${progress.extracted} dari ${progress.papers}`;
    case "analyzing":
      return "Menghitung celah riset, sekitar 5 sampai 10 menit";
    case "ready":
      return `Siap. ${progress.papers} paper`;
    case "failed":
      return "Gagal disiapkan";
  }
};

const WorkspaceCard = ({ workspace }: { workspace: Workspace }) => {
  const { data: progress } = useQuery({
    queryKey: ["workspaces", workspace.id, "progress"],
    queryFn: () => fetchProgress(workspace.id),
    refetchInterval: (query) => (isDone(query.state.data) ? false : 5000),
  });

  const percent = progress?.papers
    ? (progress.extracted / progress.papers) * 100
    : 0;
  return (
    <li className="rounded-lg border border-slate-200 bg-white p-4">
      <p className="font-semibold capitalize">{workspace.topic}</p>
      <p className="text-xs text-slate-500">
        Dibuat{" "}
        {new Date(workspace.created_at).toLocaleDateString("id-ID", {
          dateStyle: "long",
        })}
      </p>

      {progress && (
        <p className="mt-3 text-sm text-slate-700">{describe(progress)}</p>
      )}

      {progress?.status === "preparing" && (
        <div className="mt-2 h-1.5 overflow-hidden rounded-full bg-slate-100">
          <div
            className="h-full bg-primary transition-all"
            style={{ width: `${percent}%` }}
          />
        </div>
      )}
      {progress?.status === "ready" && (
        <Link to={`/workspace/${workspace.id}`}>Lihat celah riset</Link>
      )}
    </li>
  );
};

export default WorkspaceCard;
