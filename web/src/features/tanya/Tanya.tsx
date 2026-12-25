import { useState, type FormEvent } from "react";
import { fetchTanya, type TanyaData } from "./api";
import Markdown from "../../shared/Markdown";

const Celah = () => {
  const [topic, setTopic] = useState("");
  const [result, setResult] = useState<TanyaData | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    const trimmed = topic.trim();
    if (!trimmed) return;

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await fetchTanya(trimmed);
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Terjadi kesalahan");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto max-w-3xl space-y-6 p-6">
      <div>
        <h1 className="text-2xl font-bold">Tanya Riset</h1>
        <p className="text-sm text-slate-500">
          Ajukan pertanyaan, dan dapatkan jawaban dari paper beserta sumbernya.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          type="text"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          placeholder="Contoh: Apa hubungan sanitasi dengan stunting?"
          className="flex-1 rounded-md border border-slate-300 px-3 py-2 text-sm	focus:border-primary focus:outline-none"
        />
        <button
          type="submit"
          disabled={loading || !topic.trim()}
          className="rounded-md bg-primary px-4 py-2 text-sm font-medium text-white hover:bg-primary-hover disabled:opacity-50"
        >
          {loading ? "Menganalisis..." : "Cari"}
        </button>
      </form>

      {error && (
        <div className="rounded-md border border-red-200 bg-red-50 p-3 text-sm text-red-700">
          {error}
        </div>
      )}

      {result && (
        <div className="space-y-6">
          <div className="rounded-lg border border-slate-200 bg-white p-4 text-sm leading-relaxed text-slate-800 shadow-sm">
            <Markdown text={result.answer} />
          </div>

          <div className="space-y-2">
            <h2 className="text-sm font-semibold text-slate-700">Sumber</h2>
            <ol className="space-y-2">
              {result.sources.map((source, index) => (
                <li
                  key={source.id}
                  className="rounded-md border border-slate-200 bg-slate-50 p-3 text-sm"
                >
                  [{index + 1}] {source.title} ({source.year})
                </li>
              ))}
            </ol>
          </div>
        </div>
      )}
    </div>
  );
};

export default Celah;
