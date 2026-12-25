import { useState, type FormEvent } from "react";
import { fetchCelah, type CelahData } from "./api";

const Celah = () => {
  const [topic, setTopic] = useState("");
  const [result, setResult] = useState<CelahData | null>(null);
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
      const data = await fetchCelah(trimmed);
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
        <h1 className="text-2xl font-bold">Analisis Celah Penelitian</h1>
        <p className="text-sm text-slate-500">
          Masukkan topik untuk mencari paper dan merangkum research gap.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          type="text"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          placeholder="Contoh: stunting"
          className="flex-1 rounded-md border border-slate-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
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
          <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
            <div className="mb-2 flex items-center justify-between">
              <h2 className="font-semibold">
                Hasil untuk &ldquo;{result.topic}&rdquo;
              </h2>
              <span className="text-xs text-slate-500">
                {result.paper_count} paper ditemukan
              </span>
            </div>
            <div className="whitespace-pre-wrap text-sm leading-relaxed text-slate-800">
              {result.analysis}
            </div>
          </div>

          <div className="space-y-2">
            <h3 className="text-sm font-semibold text-slate-700">
              Daftar Paper
            </h3>
            <ul className="space-y-2">
              {result.papers.map((paper) => (
                <li
                  key={paper.id}
                  className="rounded-md border border-slate-200 bg-slate-50 p-3 text-sm"
                >
                  <div className="font-medium">
                    {paper.title} ({paper.year})
                  </div>
                  {paper.abstract && (
                    <p className="mt-1 text-xs text-slate-600">
                      {paper.abstract}
                    </p>
                  )}
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}
    </div>
  );
};

export default Celah;
