# Panduan Clean Code

## Prinsip umum

1. **Nama yang jelas.** Kode ditulis dalam bahasa Inggris; nama menjelaskan maksud (`findSubgraph`, bukan `getData`). Istilah produk Indonesia (peta, celah, tanya) boleh dipakai sebagai nama fitur.
2. **Satu fungsi, satu tugas.** Jika butuh kata "dan" untuk menjelaskan fungsi, pecah fungsinya.
3. **Fungsi pendek.** Target di bawah ±40 baris; lebih dari itu, pertimbangkan ekstraksi.
4. **Hindari nesting dalam.** Gunakan early return / guard clause.
5. **Tanpa magic number/string.** Gunakan konstanta bernama.
6. **Dependency lewat constructor.** Tidak ada variabel global atau singleton tersembunyi.
7. **Error ditangani eksplisit.** Jangan menelan error; beri konteks saat meneruskannya.
8. **Komentar menjelaskan "kenapa", bukan "apa".** Kode yang jelas tidak perlu komentar "apa".
9. **DRY secukupnya.** Duplikasi dua kali masih wajar; abstraksi pada kali ketiga.
10. **Tes untuk logika bisnis.** Setiap usecase/service punya unit test.

## Go

- Format: `gofmt`, `goimports`. Lint: `golangci-lint run`.
- Nama package pendek, huruf kecil, tanpa underscore (`search`, bukan `search_feature`).
- `context.Context` selalu jadi parameter pertama untuk operasi I/O.
- Bungkus error dengan konteks: `fmt.Errorf("find subgraph: %w", err)`.
- Error domain sebagai variabel: `var ErrEmptyQuery = errors.New("empty query")`; dipetakan ke HTTP status di handler.
- Interface didefinisikan **di sisi pemakai** (di `domain.go` fitur), kecil, dan spesifik.
- Jangan `panic` di kode aplikasi selain saat startup.
- Tutup resource dengan `defer` (`rows.Close()`, `session.Close(ctx)`).
- Handler tipis: parse → validasi → panggil usecase → kirim response.
- Test: table-driven test, mock lewat interface.

```go
// Baik
func (u *Usecase) Search(ctx context.Context, q string) (Subgraph, error) {
    q = strings.TrimSpace(q)
    if q == "" {
        return Subgraph{}, ErrEmptyQuery
    }
    g, err := u.repo.FindSubgraph(ctx, q, defaultLimit)
    if err != nil {
        return Subgraph{}, fmt.Errorf("search %q: %w", q, err)
    }
    return g, nil
}
```

## Python

- Tooling: `uv run ruff check .`, `uv run ruff format .`, `uv run pyright` (atau mypy), `uv run pytest`.
- Type hints wajib di semua fungsi publik.
- `snake_case` untuk fungsi/variabel, `PascalCase` untuk kelas, `UPPER_CASE` untuk konstanta.
- Interface memakai `typing.Protocol`; entity memakai `@dataclass(frozen=True)`.
- Validasi input/output API dengan Pydantic di `schemas.py`, bukan di domain.
- Konfigurasi hanya lewat `core/config.py` (pydantic-settings), tidak membaca `os.environ` di sembarang tempat.
- Prompt LLM disimpan sebagai konstanta/template terpisah, bukan string panjang di tengah fungsi.
- Logging dengan `logging`, bukan `print`.

```python
# Baik
def ask(self, question: str) -> Answer:
    if not question.strip():
        raise EmptyQuestionError()
    papers = self._retriever.retrieve(question, k=TOP_K)
    return Answer(text=self._llm.complete(build_prompt(question, papers)), sources=papers)
```

## TypeScript / React

- Tooling: ESLint, Prettier, `tsc --noEmit`, Vitest.
- `strict: true` di tsconfig; hindari `any` (gunakan `unknown` lalu persempit).
- Komponen: `PascalCase`, satu komponen utama per file. Hook: `useXxx`.
- Komponen fokus ke tampilan; data diambil lewat custom hook (TanStack Query).
- Props diberi tipe eksplisit; hindari prop drilling lebih dari 2 tingkat.
- Tidak ada hardcode warna/ukuran; gunakan token dari `shared/styles/tokens.css`.
- Ekspor fitur hanya lewat `index.ts`.

```tsx
// Baik
export function JelajahPage() {
  const [query, setQuery] = useState("");
  const { data, isLoading, error } = useSubgraph(query);

  if (error) return <ErrorState error={error} />;
  return (
    <>
      <SearchBar onSubmit={setQuery} />
      {isLoading ? <GraphSkeleton /> : <GraphCanvas graph={data} />}
    </>
  );
}
```

## Git

- Branch: `feat/jelajah-graph`, `fix/peta-color-scale`, `docs/...`.
- Conventional Commits: `feat(api): add search endpoint`, `fix(web): ...`, `refactor(ai): ...`.
- Satu PR = satu perubahan yang fokus; lolos lint dan test sebelum merge.

## Checklist review

- [ ] Nama jelas dan konsisten
- [ ] Tidak melanggar aturan lapisan (domain bebas framework)
- [ ] Tidak ada impor langsung antar-fitur
- [ ] Error ditangani dan diberi konteks
- [ ] Ada test untuk logika baru
- [ ] Tidak ada secret, `console.log`/`print` debug, atau kode mati
- [ ] Lint, format, dan type check lolos
