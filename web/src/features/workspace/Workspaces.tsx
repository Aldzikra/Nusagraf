import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useState, type FormEvent } from "react";
import { createWorkspace, fetchWorkspaces } from "./api";

const Workspaces = () => {
  const [topic, setTopic] = useState("");
  const queryClient = useQueryClient();

  const {
    data: workspaces,
    isPending,
    error,
  } = useQuery({
    queryKey: ["workspaces"],
    queryFn: fetchWorkspaces,
  });

  const create = useMutation({
    mutationFn: createWorkspace,
    onSuccess: () => {
      setTopic("");
      queryClient.invalidateQueries({ queryKey: ["workspaces"] });
    },
  });

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (topic.trim()) create.mutate(topic.trim());
  };

  return (
    <div className="mx-auto max-w-3xl space-y-6 p-6">
      <div>
        <h1 className="text-2xl font-bold">Workspace</h1>
        <p className="text-sm text-slate-500">
          Tulis satu topik. Nusagraf mengumpulkan paper 3 tahun terakhir dan
          mencari celah risetnya.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          placeholder="Contoh: Energi nuklir"
          className="flex-1 rounded-md border border-slate-300 bg-white px-3 py-2 text-sm focus:border-primary focus:outline-none"
        />

        <button
          disabled={create.isPending || !topic.trim()}
          className="rounded-md bg-primary px-4 py-2 text-sm font-medium text-white hover:bg-primary-hover disabled:opacity-50"
        >
          {create.isPending ? "Membuat ..." : "Buat Workspace"}
        </button>
      </form>

      {create.error && (
        <p className="text-sm text-red-700">{create.error.message}</p>
      )}
      {isPending && <p className="text-sm text-slate-500">Memuat...</p>}
      {error && <p className="text-sm text-red-700">{error.message}</p>}

      <ul className="space-y-2">
        {workspaces?.map((ws) => (
          <li
            key={ws.id}
            className="rounded-lg border border-slate-200 bg-white p-4"
          >
            <p className="font-semibold capitalize">{ws.topic}</p>
            <p className="text-xs text-slate-500">
              Dibuat{" "}
              {new Date(ws.created_at).toLocaleString("id-ID", {
                dateStyle: "long",
              })}
            </p>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default Workspaces;
