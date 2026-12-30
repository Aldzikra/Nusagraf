import { Link } from "react-router";
import type { Workspace } from "./api";
import ProgressInfo from "./ProgressInfo";
import { useProgress } from "./useProgress";

const WorkspaceCard = ({ workspace }: { workspace: Workspace }) => {
  const { data: progress } = useProgress(workspace.id);

  return (
    <li>
      <Link
        to={`/workspace/${workspace.id}`}
        className="block space-y-3 rounded-lg border border-slate-200 bg-white p-5 hover:border-slate-300"
      >
        <div>
          <p className="font-semibold capitalize">{workspace.topic}</p>
          <p className="text-xs text-slate-500">
            Dibuat{" "}
            {new Date(workspace.created_at).toLocaleDateString("id-ID", {
              dateStyle: "long",
            })}
          </p>
        </div>
        {progress && <ProgressInfo progress={progress} />}
      </Link>
    </li>
  );
};

export default WorkspaceCard;
