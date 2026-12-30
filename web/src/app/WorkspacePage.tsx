import { useQuery } from "@tanstack/react-query";
import { NavLink, Route, Routes, useParams } from "react-router";
import GapReport from "../features/celah/GapReport";
import PetaGraph from "../features/peta/PetaGraph";
import AskBox from "../features/tanya/AskBox";
import { fetchWorkspaces } from "../features/workspace/api";
import { useProgress } from "../features/workspace/useProgress";
import ProgressInfo from "../features/workspace/ProgressInfo";
import RetryButton from "../features/workspace/RetryButton";

const TABS = [
  { path: "", label: "Celah riset" },
  { path: "/tanya", label: "Tanya" },
  { path: "/peta", label: "Peta topik" },
];

const tabClass = ({ isActive }: { isActive: boolean }) =>
  `-mb-px border-b-2 px-1 pb-3 text-sm ${
    isActive
      ? "border-primary font-semibold text-primary"
      : "border-transparent text-slate-500 hover:text-slate-900"
  }`;

const WorkspacePage = () => {
  const { id = "" } = useParams();
  const { data: workspaces } = useQuery({
    queryKey: ["workspaces"],
    queryFn: fetchWorkspaces,
  });
  const topic =
    workspaces?.find((workspace) => workspace.id === id)?.topic ?? "";

  const { data: progress } = useProgress(id);

  return (
    <div className="mx-auto max-w-4xl space-y-8 px-6 py-10">
      <header className="space-y-6">
        <h1 className="text-3xl font-semibold tracking-tight capitalize">
          {topic}
        </h1>
        <nav
          aria-label="Isi workspace"
          className="flex gap-6 border-b border-slate-200"
        >
          {TABS.map((tab) => (
            <NavLink
              key={tab.path}
              to={`/workspace/${id}${tab.path}`}
              end
              className={tabClass}
            >
              {tab.label}
            </NavLink>
          ))}
        </nav>
      </header>

      {progress && progress.status !== "ready" && (
        <div className="space-y-4 rounded-lg border border-slate-200 bg-white p-5">
          <ProgressInfo progress={progress} />
          {progress.status === "failed" && <RetryButton workspaceId={id} />}
        </div>
      )}

      {progress?.status === "ready" && (
        <Routes key={id}>
          <Route
            index
            element={
              <GapReport
                workspaceId={id}
                topic={topic}
                retry={<RetryButton workspaceId={id} />}
              />
            }
          />
          <Route
            path="tanya"
            element={<AskBox topic={topic} workspaceId={id} />}
          />
          <Route path="peta" element={<PetaGraph workspaceId={id} />} />
        </Routes>
      )}
    </div>
  );
};

export default WorkspacePage;
