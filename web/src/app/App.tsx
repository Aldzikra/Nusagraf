import { useState } from "react";
import PetaGraph from "../features/peta/PetaGraph";
import Celah from "../features/celah/Celah";
import Tanya from "../features/tanya/Tanya";

type Paper = {
  id: string;
  title: string;
  year: number;
  abstract: string;
  doi: string;
  cited_by_count: number;
  language: string;
};

export const App = () => {
  const [query, setQuery] = useState("");
  const [papers, setPapers] = useState<Paper[]>([]);

  const [selectedPaper, setSelectedPaper] = useState<Paper | null>(null);
  const [detailLoading, setDetailLoading] = useState(false);
  const [detailError, setDetailError] = useState("");

  const handleSelectPaper = async (id: string) => {
    setDetailLoading(true);
    setDetailError("");
    try {
      const res = await fetch(
        `http://localhost:8000/api/papers/${encodeURIComponent(id)}`,
      );
      if (!res.ok) {
        throw new Error(
          res.status === 404 ? "Paper tidak ditemukan" : "Gagal Memuat Data",
        );
      }

      const json = await res.json();
      setSelectedPaper(json.data);
    } catch (err) {
      setDetailError(err instanceof Error ? err.message : "Terjadi Kesalahan");
      setSelectedPaper(null);
    } finally {
      setDetailLoading(false);
    }
  };

  const handleSearch = async () => {
    const res = await fetch(
      `http://localhost:8000/api/search?q=${encodeURIComponent(query)}`,
    );
    const json = await res.json();
    setPapers(json.data);
  };

  return (
    <div>
      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Cari riset..."
      />
      <button onClick={handleSearch}>Cari</button>

      <ul>
        {papers.map((p) => (
          <li key={p.id}>
            <button type="button" onClick={() => handleSelectPaper(p.id)}>
              {p.title} {p.year}
            </button>
          </li>
        ))}
      </ul>
      {detailError && <p>{detailError}</p>}
      {selectedPaper && !detailLoading && (
        <section>
          <h2>{selectedPaper.title}</h2>
          <p>
            Tahun: {selectedPaper.year} Sitasi: {selectedPaper.cited_by_count}{" "}
            Bahasa: {selectedPaper.language || "-"}
          </p>
          <p>DOI: {selectedPaper.doi || "-"}</p>
          <p>{selectedPaper.abstract || "Abstrak tidak tersedia"}</p>
        </section>
      )}

      <PetaGraph />

      <Celah />

      <Tanya />
    </div>
  );
};
