import { useMutation } from "@tanstack/react-query";
import { useState, type FormEvent } from "react";
import Markdown from "../../shared/Markdown";
import { askWorkspace } from "./api";

const AskBox = ({
  workspaceId,
  topic,
}: {
  workspaceId: string;
  topic: string;
}) => {
  const [question, setQuestion] = useState("");

  const ask = useMutation({
    mutationFn: (text: string) => askWorkspace(text, workspaceId),
  });

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (question.trim()) ask.mutate(question.trim());
  };

  return (
    <section className="space-y-3">
      <h2 className="text-lg font-bold">Tanya paper di workspace ini</h2>

      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder={`Tanya sesuatu tentang ${topic}`}
          className="flex-1 rounded-md border border-slate-300 bg-white px-3 py-2 text-sm focus:border-primary focus:outline-none"
        />
        <button
          disabled={ask.isPending || !question.trim()}
          className="rounded-md bg-primary px-4 py-2 text-sm font-medium text-white hover:bg-primary-hover disabled:opacity-50"
        >
          {ask.isPending ? "Membaca paper..." : "Tanya"}
        </button>
      </form>

      {ask.error && <p className="text-sm text-red-700">{ask.error.message}</p>}

      {ask.data && (
        <div className="space-y-4 rounded-lg border border-slate-200 bg-white p-5">
          <Markdown text={ask.data.answer} />
          <ol className="space-y-1 border-t border-slate-200 pt-4 text-sm text-slate-600">
            {ask.data.sources.map((source, index) => (
              <li key={source.id}>
                [{index + 1}]{" "}
                {source.doi ? (
                  <a
                    href={source.doi}
                    target="_blank"
                    rel="noreferrer"
                    className="hover:text-primary hover:underline"
                  >
                    {source.title}
                  </a>
                ) : (
                  source.title
                )}{" "}
                ({source.year})
              </li>
            ))}
          </ol>
        </div>
      )}
    </section>
  );
};

export default AskBox;
