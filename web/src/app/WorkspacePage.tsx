import { useQuery } from "@tanstack/react-query";
import { Link, useParams } from "react-router";
import { fetchWorkspaces } from "../features/workspace/api";
import GapReport from "../features/celah/GapReport";
import AskBox from "../features/tanya/AskBox";
import PetaGraph from "../features/peta/PetaGraph";

const WorkspacePage = () => {
  const { id = "" } = useParams();
  const { data: workspaces } = useQuery({
    queryKey: ["workspaces"],
    queryFn: fetchWorkspaces,
  });
  const topic =
    workspaces?.find((workspace) => workspace.id === id)?.topic ?? "";

  return (
    <div className="mx-auto max-w-3xl space-y-6 p-6">
      <Link
        to="/workspace"
        className="text-sm text-slate-500 hover:text-slate-900"
      >
        Kembali ke daftar
      </Link>
      <h1 className="text-2xl font-bold capitalized">{topic}</h1>
      <AskBox workspaceId={id} topic={topic} />
      <PetaGraph workspaceId={id} />
      <GapReport workspaceId={id} topic={topic} />
    </div>
  );
};

export default WorkspacePage;
