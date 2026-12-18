import { useState } from "react";

type Paper = {
  id: string;
  title: string;
  year: number;
  abstract: string;
  doi: string;
  citedByCount: number;
  language: string;
};

export const App = () => {
  const [query, setQuery] = useState("");
  const [papers, setPapers] = useState<Paper[]>([]);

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
            {p.title} ({p.year})
          </li>
        ))}
      </ul>
    </div>
  );
};
