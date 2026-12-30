import { useQuery } from "@tanstack/react-query";
import { fetchProgress, type Progress } from "./api";

const isDone = (progress?: Progress) =>
  progress?.status === "ready" || progress?.status === "failed";

export const useProgress = (workspaceId: string) =>
  useQuery({
    queryKey: ["workspaces", workspaceId, "progress"],
    queryFn: () => fetchProgress(workspaceId),
    refetchInterval: (query) => (isDone(query.state.data) ? false : 5000),
  });
