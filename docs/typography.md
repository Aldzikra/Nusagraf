# Tipografi Nusagraf

## Keluarga font

| Peran | Font | Penggunaan |
|---|---|---|
| **Utama (semua teks)** | **Plus Jakarta Sans** | Logo, judul, tombol, menu, label, dashboard, label node graf, abstrak, jawaban Nusagraf Tanya |
| **Monospace** | **JetBrains Mono** | DOI, ID paper, query Cypher, kode |

Mengikuti identitas Socialabs, Nusagraf memakai **satu keluarga font** (Plus Jakarta Sans) untuk semua teks.

Semua font gratis dan open source (Google Fonts).

**Kenapa Plus Jakarta Sans:** dibuat oleh studio desain Indonesia (Tokotype) untuk identitas Jakarta. Modern, mudah dibaca di ukuran kecil, dan selaras dengan misi Nusagraf mengangkat riset Nusantara.

## Aturan utama

1. **Satu keluarga font.** Semua teks memakai Plus Jakarta Sans; teks bacaan panjang dibedakan lewat ukuran 17px dan line-height 1.75, bukan font lain.
2. **Dua ketebalan per font:** 400 (regular) dan 600 (semibold). Logo boleh 700.
3. **Sentence case.** Hindari judul huruf kapital semua.
4. **Angka tabel dan statistik** memakai `font-variant-numeric: tabular-nums`.

## Skala tipografi

| Token | Elemen | Font | Ukuran / tebal / line-height |
|---|---|---|---|
| `text-display` | Hero landing page | Plus Jakarta Sans | 40px / 700 / 1.2 |
| `text-h1` | Judul halaman | Plus Jakarta Sans | 32px / 600 / 1.25 |
| `text-h2` | Judul bagian | Plus Jakarta Sans | 24px / 600 / 1.3 |
| `text-h3` | Judul kartu, judul paper | Plus Jakarta Sans | 18px / 600 / 1.4 |
| `text-body` | Teks UI umum | Plus Jakarta Sans | 16px / 400 / 1.6 |
| `text-reading` | Abstrak, jawaban chat | Plus Jakarta Sans | 17px / 400 / 1.75 |
| `text-ui` | Tombol, menu | Plus Jakarta Sans | 14px / 500 / 1.4 |
| `text-caption` | Label, metadata | Plus Jakarta Sans | 13px / 400 / 1.5 |
| `text-micro` | Label node graf | Plus Jakarta Sans | 11–12px / 500 / 1.3 |
| `text-code` | DOI, kode | JetBrains Mono | 13px / 400 / 1.5 |

Ukuran minimum: 11px.

## Token CSS

```css
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400&display=swap');

:root {
  --font-sans: 'Plus Jakarta Sans', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, monospace;

  --text-display: 40px;
  --text-h1: 32px;
  --text-h2: 24px;
  --text-h3: 18px;
  --text-body: 16px;
  --text-reading: 17px;
  --text-ui: 14px;
  --text-caption: 13px;
  --text-micro: 12px;
}

body {
  font-family: var(--font-sans);
  font-size: var(--text-body);
  line-height: 1.6;
  color: var(--color-text);
}

.reading { font-size: var(--text-reading); line-height: 1.75; max-width: 70ch; }
.mono    { font-family: var(--font-mono); }
.num     { font-variant-numeric: tabular-nums; }
```

## Contoh penerapan

| Komponen | Gaya |
|---|---|
| Kartu paper | Judul `text-h3`, penulis & tahun `text-caption`, abstrak `.reading`, DOI `.mono` |
| Dashboard | Angka besar Plus Jakarta Sans 600 + `.num`, label `text-caption` |
| Chat Nusagraf Tanya | Pertanyaan pengguna `text-body`, jawaban `.reading`, kutipan sumber `text-caption` |
| Graf | Label node `text-micro` |

