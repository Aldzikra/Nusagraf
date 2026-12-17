# Desain Database Nusagraf

Nusagraf memakai dua database dengan tugas berbeda:

| Database       | Menyimpan                                                                                          | Diakses oleh                                                             |
| -------------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| **Neo4j**      | Knowledge graph riset: paper, peneliti, kampus, provinsi, konsep, metode, jurnal, SDG, celah riset | `api` (baca), `ai-service` (tulis saat ingest, baca saat GraphRAG & gap) |
| **PostgreSQL** | Data aplikasi: user, sesi, percakapan, item tersimpan, topik dipantau, job ingest                  | `api` (pgxpool)                                                          |

**Aturan utama:** data riset hanya ada di Neo4j. PostgreSQL menyimpan referensi ke node graf lewat ID teks (misalnya `paper_id = 'W2741809807'` dari OpenAlex), bukan salinan datanya.

Penamaan di kode dan database memakai bahasa Inggris (sesuai `clean-code.md`); istilah Indonesia hanya untuk UI.

---

## 1. Neo4j: knowledge graph

### Node

| Label         | Properti utama                                                                                                   | Keterangan                                     |
| ------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| `Paper`       | `id` (OpenAlex), `doi`, `title`, `abstract`, `year`, `language`, `citedByCount`, `embedding` (float[]), `source` | Publikasi                                      |
| `Author`      | `id`, `name`, `orcid`, `hIndex`, `worksCount`                                                                    | Peneliti                                       |
| `Institution` | `id`, `name`, `ror`, `type` (`university`, `government`, ...)                                                    | Kampus / lembaga                               |
| `Province`    | `code` (kode BPS, mis. `53`), `name`, `population`, `stuntingPrevalence`, ...                                    | 38 provinsi                                    |
| `Regency`     | `code` (kode BPS), `name`, `type` (`kabupaten`/`kota`)                                                           | Opsional, untuk lokasi studi lebih detail      |
| `Concept`     | `id`, `name`, `nameEn`, `level`                                                                                  | Topik / konsep (dari OpenAlex + ekstraksi LLM) |
| `Method`      | `name`, `category` (`ml`, `statistik`, `kualitatif`, ...)                                                        | Metode penelitian                              |
| `Journal`     | `issn`, `name`, `sintaRank` (`S1`–`S6`), `publisher`                                                             | Jurnal                                         |
| `SDG`         | `number` (1–17), `name`                                                                                          | Tujuan pembangunan berkelanjutan               |
| `Gap`         | `id`, `score`, `explanation`, `paperCount`, `computedAt`, `status`                                               | Hasil analisis celah riset                     |

### Relasi

```
(:Author)-[:AUTHORED {position}]->(:Paper)
(:Author)-[:AFFILIATED_WITH {since, until}]->(:Institution)
(:Institution)-[:LOCATED_IN]->(:Province)
(:Regency)-[:PART_OF]->(:Province)
(:Paper)-[:CITES]->(:Paper)
(:Paper)-[:ABOUT {score}]->(:Concept)
(:Concept)-[:SUBTOPIC_OF]->(:Concept)
(:Paper)-[:USES]->(:Method)
(:Paper)-[:STUDIES_LOCATION {confidence}]->(:Province|:Regency)
(:Paper)-[:PUBLISHED_IN]->(:Journal)
(:Paper)-[:RELATES_TO]->(:SDG)
(:Author)-[:CO_AUTHORED {weight}]->(:Author)          // turunan, dihitung ulang berkala
(:Province)-[:NEIGHBOR_OF]->(:Province)               // untuk graf peta
(:Gap)-[:INVOLVES]->(:Concept|:Method|:Province)
```

Properti `confidence` dan `score` dipakai karena hasil ekstraksi LLM tidak selalu pasti; query bisa menyaring `WHERE r.confidence >= 0.7`.

### Constraint & index

```cypher
CREATE CONSTRAINT paper_id IF NOT EXISTS FOR (n:Paper) REQUIRE n.id IS UNIQUE;
CREATE CONSTRAINT author_id IF NOT EXISTS FOR (n:Author) REQUIRE n.id IS UNIQUE;
CREATE CONSTRAINT institution_id IF NOT EXISTS FOR (n:Institution) REQUIRE n.id IS UNIQUE;
CREATE CONSTRAINT province_code IF NOT EXISTS FOR (n:Province) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT regency_code IF NOT EXISTS FOR (n:Regency) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT concept_id IF NOT EXISTS FOR (n:Concept) REQUIRE n.id IS UNIQUE;
CREATE CONSTRAINT method_name IF NOT EXISTS FOR (n:Method) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT journal_issn IF NOT EXISTS FOR (n:Journal) REQUIRE n.issn IS UNIQUE;
CREATE CONSTRAINT sdg_number IF NOT EXISTS FOR (n:SDG) REQUIRE n.number IS UNIQUE;
CREATE CONSTRAINT gap_id IF NOT EXISTS FOR (n:Gap) REQUIRE n.id IS UNIQUE;

CREATE INDEX paper_year IF NOT EXISTS FOR (n:Paper) ON (n.year);
CREATE INDEX author_name IF NOT EXISTS FOR (n:Author) ON (n.name);
CREATE INDEX concept_name IF NOT EXISTS FOR (n:Concept) ON (n.name);

CREATE FULLTEXT INDEX paper_text IF NOT EXISTS
FOR (n:Paper) ON EACH [n.title, n.abstract];

CREATE FULLTEXT INDEX entity_name IF NOT EXISTS
FOR (n:Concept|Method|Author|Institution) ON EACH [n.name];

// Dimensi mengikuti model embedding yang dipakai (contoh: 768)
CREATE VECTOR INDEX paper_embedding IF NOT EXISTS
FOR (n:Paper) ON (n.embedding)
OPTIONS { indexConfig: { `vector.dimensions`: 768, `vector.similarity_function`: 'cosine' } };
```

### Query per fitur

**Jelajah: subgraf untuk sebuah topik**

```cypher
CALL db.index.fulltext.queryNodes('paper_text', $q) YIELD node AS p, score
WITH p ORDER BY score DESC LIMIT 40
OPTIONAL MATCH (p)-[r:ABOUT|USES|STUDIES_LOCATION]->(x)
OPTIONAL MATCH (a:Author)-[:AUTHORED]->(p)
RETURN p, collect(DISTINCT x) AS related, collect(DISTINCT a)[..5] AS authors;
```

**Peta: jumlah riset per provinsi untuk sebuah konsep**

```cypher
MATCH (pv:Province)
OPTIONAL MATCH (pv)<-[l:STUDIES_LOCATION]-(p:Paper)-[:ABOUT]->(:Concept {id: $conceptId})
WHERE l.confidence >= 0.7 AND p.year >= $fromYear
RETURN pv.code, pv.name, count(p) AS paperCount
ORDER BY paperCount;
```

**Celah: metode populer yang belum dipakai untuk sebuah konsep**

```cypher
MATCH (c:Concept {id: $conceptId}), (m:Method)
WHERE COUNT { (m)<-[:USES]-(:Paper) } >= 20
  AND NOT EXISTS { (c)<-[:ABOUT]-(:Paper)-[:USES]->(m) }
RETURN m.name AS method, COUNT { (m)<-[:USES]-(:Paper) } AS usedElsewhere
ORDER BY usedElsewhere DESC LIMIT 10;
```

**Celah: kombinasi konsep × provinsi yang minim riset**

```cypher
MATCH (c:Concept {id: $conceptId}), (pv:Province)
OPTIONAL MATCH (pv)<-[:STUDIES_LOCATION]-(p:Paper)-[:ABOUT]->(c)
WITH pv, count(p) AS n
WHERE n <= $maxPapers
RETURN pv.name, n, pv.stuntingPrevalence AS need
ORDER BY need DESC;
```

**Tanya (GraphRAG): paper paling relevan + konteks graf**

```cypher
CALL db.index.vector.queryNodes('paper_embedding', 8, $embedding) YIELD node AS p, score
OPTIONAL MATCH (p)-[:ABOUT]->(c:Concept)
OPTIONAL MATCH (p)-[:USES]->(m:Method)
OPTIONAL MATCH (p)-[:STUDIES_LOCATION]->(pv:Province)
RETURN p.id, p.title, p.abstract, p.year, score,
       collect(DISTINCT c.name) AS concepts, collect(DISTINCT m.name) AS methods,
       collect(DISTINCT pv.name) AS provinces;
```

**Pakar: jalur kolaborasi terpendek**

```cypher
MATCH (a:Author {id: $from}), (b:Author {id: $to}),
      path = shortestPath((a)-[:CO_AUTHORED*..4]-(b))
RETURN path;
```

### Penulisan saat ingest

Selalu pakai `MERGE` pada key unik agar ingest bisa diulang tanpa duplikasi, dan tulis per batch dengan `UNWIND`:

```cypher
UNWIND $papers AS row
MERGE (p:Paper {id: row.id})
SET p.title = row.title, p.abstract = row.abstract, p.year = row.year,
    p.doi = row.doi, p.citedByCount = row.citedByCount, p.source = 'openalex';
```

---

## 2. PostgreSQL: data aplikasi

Konvensi: primary key `uuid` (`gen_random_uuid()`), waktu `timestamptz`, nama tabel jamak `snake_case`, setiap tabel punya `created_at`; tabel yang bisa diubah punya `updated_at`.

### Diagram relasi

```
users 1──1 user_profiles
users 1──* user_interests
users 1──* refresh_tokens
users 1──* conversations 1──* messages 1──* message_sources
users 1──* saved_items
users 1──* watched_topics
users 1──* gap_feedback
ingest_jobs (independen)
```

### Skema

```sql
CREATE EXTENSION IF NOT EXISTS citext;

CREATE TYPE user_role AS ENUM ('student', 'lecturer', 'researcher', 'government', 'industry', 'other');
CREATE TYPE message_role AS ENUM ('user', 'assistant');
CREATE TYPE saved_kind AS ENUM ('paper', 'gap', 'graph', 'author', 'province');
CREATE TYPE job_status AS ENUM ('queued', 'running', 'succeeded', 'failed');

CREATE TABLE users (
    id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    email         citext UNIQUE NOT NULL,
    password_hash text,                         -- NULL jika login Google
    google_sub    text UNIQUE,
    name          text NOT NULL,
    created_at    timestamptz NOT NULL DEFAULT now(),
    updated_at    timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE user_profiles (
    user_id        uuid PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    role           user_role NOT NULL DEFAULT 'other',
    institution_id text,                        -- id node Institution di Neo4j
    province_code  text,                        -- kode BPS
    onboarded_at   timestamptz,
    updated_at     timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE user_interests (
    user_id    uuid REFERENCES users(id) ON DELETE CASCADE,
    concept_id text NOT NULL,                   -- id node Concept
    created_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (user_id, concept_id)
);

CREATE TABLE refresh_tokens (
    id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id    uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash text UNIQUE NOT NULL,            -- simpan hash, bukan token asli
    expires_at timestamptz NOT NULL,
    revoked_at timestamptz,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE conversations (
    id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id    uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title      text NOT NULL DEFAULT 'Percakapan baru',
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX conversations_user_idx ON conversations (user_id, updated_at DESC);

CREATE TABLE messages (
    id              uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id uuid NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
    role            message_role NOT NULL,
    content         text NOT NULL,
    model           text,                        -- model LLM yang menjawab
    latency_ms      integer,
    created_at      timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX messages_conversation_idx ON messages (conversation_id, created_at);

CREATE TABLE message_sources (
    message_id uuid REFERENCES messages(id) ON DELETE CASCADE,
    paper_id   text NOT NULL,                    -- id node Paper
    rank       smallint NOT NULL,                -- nomor kutipan [1], [2], ...
    score      real,
    PRIMARY KEY (message_id, paper_id)
);

CREATE TABLE saved_items (
    id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id    uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    kind       saved_kind NOT NULL,
    ref_id     text NOT NULL,                    -- id node di Neo4j, atau id graf tersimpan
    title      text NOT NULL,
    payload    jsonb NOT NULL DEFAULT '{}',      -- mis. posisi node & filter untuk 'graph'
    note       text,
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (user_id, kind, ref_id)
);
CREATE INDEX saved_items_user_idx ON saved_items (user_id, kind, created_at DESC);

CREATE TABLE watched_topics (
    user_id         uuid REFERENCES users(id) ON DELETE CASCADE,
    concept_id      text NOT NULL,
    last_notified_at timestamptz,
    created_at      timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (user_id, concept_id)
);

CREATE TABLE gap_feedback (
    id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id    uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    gap_id     text NOT NULL,                    -- id node Gap
    useful     boolean NOT NULL,
    comment    text,
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (user_id, gap_id)
);

CREATE TABLE ingest_jobs (
    id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    source      text NOT NULL,                   -- 'openalex', 'upload', ...
    query       jsonb NOT NULL,                  -- parameter ingest
    status      job_status NOT NULL DEFAULT 'queued',
    total       integer,
    processed   integer NOT NULL DEFAULT 0,
    error       text,
    started_at  timestamptz,
    finished_at timestamptz,
    created_at  timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ingest_jobs_status_idx ON ingest_jobs (status, created_at);
```

### Catatan

- `updated_at` diperbarui di repository Go (atau trigger), konsisten di semua tabel.
- Karena referensi ke Neo4j berupa teks, integritasnya dijaga di aplikasi: saat node dihapus/di-merge di graf, job pembersihan menandai `saved_items` yang yatim.
- Migration disimpan di `api/migrations/` dengan penomoran berurutan (mis. `000001_init.up.sql` / `.down.sql`) dan dijalankan dengan `golang-migrate`.

---

## 3. Alur data antar-database

```
OpenAlex ──(ai-service/ingest)──► Neo4j: MERGE Paper, Author, Institution, Concept
                                   │
                ai-service/extract ┘► tambah Method, STUDIES_LOCATION, RELATES_TO (LLM)
                                   │
            ai-service/celah (job) ┘► buat/perbarui node Gap

web ──► api (Go)
         ├─ Jelajah / Peta / Celah / Pakar ──► Neo4j (read)
         ├─ Tanya ──► ai-service (GraphRAG, baca Neo4j) ──► simpan messages + message_sources di PostgreSQL
         └─ Auth, tersimpan, riwayat, topik dipantau ──► PostgreSQL
```
