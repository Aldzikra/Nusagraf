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

CREATE TABLE workspaces (
    id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id    uuid REFERENCES users(id) ON DELETE CASCADE,  -- NULL sampai auth dibuat
    topic      text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX workspaces_user_idx ON workspaces (user_id, created_at DESC);