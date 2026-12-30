import { useMutation, useQueryClient } from "@tanstack/react-query";
import { retryWorkspace, type Progress } from "./api";

const RetryButton = ({ workspaceId }: { workspaceId: string }) => {
  const queryClient = useQueryClient();

  const retry = useMutation({
    mutationFn: () => retryWorkspace(workspaceId),
    onSuccess: () => {
      const restarted: Progress = {
        status: "preparing",
        papers: 0,
        extracted: 0,
      };
      queryClient.setQueryData(
        ["workspaces", workspaceId, "progress"],
        restarted,
      );
    },
  });

  return (
    <div className="space-y-2">
      <button
        onClick={() => retry.mutate()}
        disabled={retry.isPending}
        className="rounded-md bg-primary px-4 py-2 text-sm font-medium text-white hover:bg-primary-hover disabled:opacity-50"
      >
        {retry.isPending ? "Memulai..." : "Coba lagi"}
      </button>
      {retry.error && (
        <p className="text-sm text-red-700">{retry.error.message}</p>
      )}
    </div>
  );
};

export default RetryButton;
