# Clean Architecture & Struktur Folder

Nusagraf memakai **clean architecture** yang diorganisasi secara **feature-based**: kode dikelompokkan per fitur bisnis, dan di dalam setiap fitur ada lapisan yang jelas.

## Gambaran sistem

```
web (Vite + React + TS)
   │  HTTP/JSON
api (Go + Gin) ── PostgreSQL (pgxpool): user, riwayat chat
   │         └─── Neo4j: knowledge graph riset
   │  HTTP
ai-service (Python + uv + FastAPI): ekstraksi, GraphRAG, gap analysis
   └─── Neo4j
```

## Fitur

| Fitur | Nama produk | Fungsi |
|---|---|---|
| `search` / `jelajah` | Nusagraf Jelajah | Pencarian + graf riset interaktif |
| `peta` | Nusagraf Peta | Riset per provinsi |
| `celah` | Nusagraf Celah | Research gap finder |
| `tanya` | Nusagraf Tanya | Chat GraphRAG |
| `paper` | - | Detail paper & node |
| `auth` | - | Autentikasi |
| `ingest` (ai-service) | - | Ambil & proses data OpenAlex |

## Lapisan

```
┌───────────────────────────────┐
│ Adapter: handler, repository, │  ← tahu Gin, Neo4j, FastAPI, HTTP
│ router, client eksternal      │
│  ┌─────────────────────────┐  │
│  │ Usecase / service       │  │  ← logika bisnis aplikasi
│  │  ┌───────────────────┐  │  │
│  │  │ Domain            │  │  │  ← entity + interface (port)
│  │  └───────────────────┘  │  │
│  └─────────────────────────┘  │
└───────────────────────────────┘
```

**Aturan ketergantungan:** panah impor selalu mengarah ke dalam.

- **Domain** tidak mengimpor apa pun dari framework atau database.
- **Usecase** hanya bergantung pada domain dan interface (port).
- **Adapter** mengimplementasikan interface dan boleh mengenal teknologi spesifik.
- **Composition root** (`main.go`, `main.py`, `app/providers.tsx`) adalah satu-satunya tempat yang merakit semuanya.

## Aturan antar-fitur

- Satu fitur **tidak mengimpor internal** fitur lain.
- Kebutuhan bersama dipindahkan ke `pkg/` (Go), `shared/` (Python & web).
- Jika fitur A butuh data fitur B, A mendefinisikan interface sendiri; adapter-nya dirakit di composition root.

---

## API: Go (`api/`)

```
api/
├── cmd/api/main.go              # composition root
├── internal/
│   ├── feature/
│   │   ├── search/
│   │   │   ├── domain.go        # entity + interface Repository
│   │   │   ├── usecase.go       # logika bisnis
│   │   │   ├── repository.go    # implementasi Neo4j
│   │   │   ├── handler.go       # Gin handler
│   │   │   ├── dto.go           # request/response JSON
│   │   │   └── usecase_test.go
│   │   ├── paper/
│   │   ├── peta/
│   │   ├── celah/
│   │   ├── tanya/
│   │   └── auth/
│   └── server/
│       └── router.go            # registrasi route semua fitur
├── pkg/                         # infrastruktur bersama, tanpa logika bisnis
│   ├── config/
│   ├── database/                # pgxpool + neo4j driver
│   ├── aiclient/                # HTTP client ke ai-service
│   ├── middleware/
│   └── httpx/                   # response & error standar
└── migrations/
```

> Catatan: `pkg/llm` diganti menjadi `pkg/aiclient`. Semua panggilan LLM dilakukan di ai-service agar logika AI tidak terpecah di dua bahasa.

### Pola fitur

```go
// domain.go
type Node struct { ID, Label, Type string }
type Subgraph struct { Nodes []Node; Edges []Edge }

type Repository interface {
    FindSubgraph(ctx context.Context, query string, limit int) (Subgraph, error)
}

// usecase.go
type Usecase struct{ repo Repository }

func NewUsecase(repo Repository) *Usecase { return &Usecase{repo: repo} }

func (u *Usecase) Search(ctx context.Context, query string) (Subgraph, error) {
    query = strings.TrimSpace(query)
    if query == "" {
        return Subgraph{}, ErrEmptyQuery
    }
    return u.repo.FindSubgraph(ctx, query, defaultLimit)
}

// handler.go
type Handler struct{ uc *Usecase }

func (h *Handler) Register(r *gin.RouterGroup) { r.GET("/search", h.search) }

// main.go
searchRepo := search.NewNeo4jRepository(neoDriver)
searchUC := search.NewUsecase(searchRepo)
search.NewHandler(searchUC).Register(api)
```

---

## AI service: Python + uv (`ai-service/`)

```
ai-service/
├── pyproject.toml
├── uv.lock
├── src/ai_service/
│   ├── main.py                  # FastAPI app, include router per fitur
│   ├── core/
│   │   ├── config.py            # pydantic-settings
│   │   └── dependencies.py      # wiring driver & client
│   ├── shared/
│   │   ├── llm/                 # port LLMClient + adapter
│   │   └── graph/               # adapter Neo4j
│   └── features/
│       ├── ingest/
│       │   ├── domain.py        # dataclass Paper, Author, Concept
│       │   ├── ports.py         # Protocol: PaperSource, GraphWriter
│       │   ├── service.py       # ambil -> ekstrak -> simpan
│       │   ├── adapters/openalex.py
│       │   └── cli.py
│       ├── extract/
│       ├── tanya/
│       │   ├── domain.py
│       │   ├── ports.py
│       │   ├── service.py
│       │   ├── router.py        # FastAPI endpoint
│       │   └── schemas.py       # Pydantic request/response
│       └── celah/
└── tests/features/...
```

### Pola fitur

```python
# ports.py
class PaperRetriever(Protocol):
    def retrieve(self, question: str, k: int) -> list[Paper]: ...

class LLMClient(Protocol):
    def complete(self, prompt: str) -> str: ...

# service.py
class AskService:
    def __init__(self, retriever: PaperRetriever, llm: LLMClient) -> None:
        self._retriever = retriever
        self._llm = llm

    def ask(self, question: str) -> Answer:
        papers = self._retriever.retrieve(question, k=5)
        text = self._llm.complete(build_prompt(question, papers))
        return Answer(text=text, sources=papers)
```

`service.py` dites dengan fake retriever dan fake LLM, tanpa Neo4j atau API.

Perintah: `uv sync`, `uv run uvicorn ai_service.main:app --reload`, `uv run pytest`, `uv run ruff check .`

---

## Web: Vite + React + TS (`web/`)

```
web/src/
├── app/
│   ├── App.tsx
│   ├── router.tsx
│   └── providers.tsx            # QueryClient, tema
├── features/
│   ├── jelajah/
│   │   ├── api/                 # searchApi.ts
│   │   ├── hooks/               # useSubgraph (TanStack Query)
│   │   ├── components/          # GraphCanvas, NodeDetailPanel
│   │   ├── types.ts
│   │   └── index.ts             # public API fitur
│   ├── peta/
│   ├── celah/
│   └── tanya/
├── shared/
│   ├── ui/                      # Button, Card, Badge
│   ├── lib/http.ts              # fetch wrapper
│   ├── hooks/
│   └── styles/tokens.css        # warna + tipografi
└── main.tsx
```

### Aturan

- Halaman/route hanya mengimpor dari `features/<nama>/index.ts`.
- Komponen tidak memanggil `fetch` langsung: `components` → `hooks` → `api`.
- `features/*` boleh mengimpor `shared/`, tidak boleh saling impor.
- Dipaksakan dengan ESLint (`eslint-plugin-boundaries` atau `no-restricted-imports`).

---

## Kontrak antar-service

- Web hanya berbicara dengan API Go (`/api/...`), tidak langsung ke ai-service.
- API Go memanggil ai-service lewat `pkg/aiclient`.
- Format error seragam:

```json
{ "error": { "code": "EMPTY_QUERY", "message": "Kata kunci tidak boleh kosong" } }
```
