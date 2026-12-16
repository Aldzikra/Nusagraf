# Prompt Google Stitch: Nusagraf

Panduan membuat mockup dan prototype interaktif Nusagraf di Google Stitch.

## Cara pakai

1. **Mulai dengan Prompt 0 (Brand & design system)** supaya Stitch menangkap gaya visualnya.
2. Buat **satu layar per prompt** (Prompt 1–10). Stitch lebih konsisten jika satu prompt = satu layar.
3. Setiap layar baru, tempelkan dulu **blok "Konteks brand"** di bawah, lalu prompt layarnya.
4. Setelah semua layar jadi, sambungkan dengan **alur prototype** di bagian akhir.
5. Prompt ditulis dalam bahasa Inggris (hasil Stitch lebih akurat), tetapi semua teks UI dalam bahasa Indonesia.
6. Jika hasil kurang pas, perbaiki dengan prompt pendek dan spesifik (lihat bagian "Prompt perbaikan").

---

## Konteks brand (tempel di awal setiap prompt layar)

```
Product: Nusagraf, an AI-powered knowledge graph platform for Indonesian research. Tagline: "Menghubungkan riset Nusantara." All UI copy in Bahasa Indonesia.
Style: professional, academic, modern, clean SaaS look. Flat design, no gradients, no heavy shadows, generous whitespace, 8px spacing grid.
Colors (Socialabs identity, Tailwind-based): primary red #D81B27 (hover #B81622, tint #FEF2F2 and #FEE2E2). Neutrals slate: page background #F8FAFC, secondary background #F1F5F9, surface white #FFFFFF, border #E2E8F0, placeholder/icons #94A3B8, secondary text #64748B, body text #334155, headings #0F172A. Status: success #059669, error #DC2626, info #2563EB, warning #D97706. Chart colors: #3B82F6, #A855F7, #EC4899, #F97316, #14B8A6, #06B6D4, #EAB308, #8B5CF6. Use red sparingly (max 10% of screen): primary buttons, logo, focus borders, active states, paper nodes.
Graph node colors: paper = red #D81B27, concept = emerald #059669, method = blue #2563EB, researcher = purple #A855F7, institution = teal #14B8A6, research gap = amber #D97706 with dashed outline.
Typography: Plus Jakarta Sans for all text (UI, headings, numbers, abstracts, AI answers). JetBrains Mono only for DOI and IDs.
Radius: 8px buttons and inputs, 12px cards. Icons: thin outline style.
Logo: small connected nodes forming the letter N (red #D81B27 nodes, one amber #D97706 node) + wordmark "Nusagraf" in Plus Jakarta Sans bold.
Desktop web, 1440px width.
```

---

## Prompt 0: Brand & design system board

```
Create a brand and design system board for "Nusagraf", an AI knowledge graph platform for Indonesian research. Tagline: "Menghubungkan riset Nusantara." Visual identity follows Socialabs: red primary, slate neutrals, Plus Jakarta Sans.

Show these sections on one board:
1. Logo: an icon of 4 connected circular nodes forming the letter N, three nodes in red #D81B27 and one in amber #D97706, thin connecting lines. Wordmark "Nusagraf" in Plus Jakarta Sans bold, color #0F172A. Show logo on #F8FAFC, on white, and on dark #020617. Also a small app icon version.
2. Color palette with labeled swatches and hex codes: primary red #D81B27, hover #B81622, active #B3121D, tints #FEF2F2 and #FEE2E2; slate neutrals #F8FAFC, #F1F5F9, #E2E8F0, #94A3B8, #64748B, #334155, #0F172A, #020617; status colors success #059669, error #DC2626, info #2563EB, warning #D97706; chart colors #3B82F6, #A855F7, #EC4899, #F97316, #14B8A6, #06B6D4, #EAB308, #8B5CF6.
3. Typography specimens in Plus Jakarta Sans: Display 40, H1 32, H2 24, H3 18, Body 16, Reading 17 (Indonesian paragraph sample), UI 14, Caption 13. JetBrains Mono sample "doi:10.1234/nusagraf.2026".
4. Components: primary button (red, white text), secondary button (red outline), ghost button, text input with red focus border, search bar with icon, badges (red tint "Kesehatan", amber tint "Potensi celah riset"), research paper card, toggle, tabs, tooltip, success/error/info/warning alerts.
5. Graph node legend: Paper (red), Konsep (emerald), Metode (blue), Peneliti (purple), Kampus (teal), Celah riset (amber dashed).

Clean, flat, modern, lots of whitespace.
```

---

## Prompt 1: Landing page

```
[Konteks brand]

Design the public landing page for Nusagraf.

Sections top to bottom:
1. Navbar: logo left; menu "Fitur", "Cara kerja", "Data", "Tentang"; right side "Masuk" (ghost) and "Mulai jelajah" (primary red button).
2. Hero: headline "Peta pengetahuan riset Indonesia", subheadline "Temukan riset, pakar, dan celah penelitian dari ribuan publikasi Indonesia dalam hitungan detik." Large search bar with placeholder "Cari topik riset, misalnya: stunting di NTT" and red button "Jelajahi". Below it, quick topic chips: "Stunting", "Banjir rob", "Energi terbarukan", "UMKM digital". On the right, an illustration of a knowledge graph whose nodes subtly form the shape of the Indonesian archipelago, using the node colors.
3. Stats row with 4 metric cards: "10.000+ paper", "3.200 peneliti", "180 kampus", "38 provinsi".
4. Features grid with 4 cards and outline icons: "Nusagraf Jelajah" (graf riset interaktif), "Nusagraf Peta" (riset per provinsi), "Nusagraf Celah" (temukan celah riset), "Nusagraf Tanya" (tanya riset dalam bahasa Indonesia).
5. "Cara kerja" section: 3 steps with numbers: "Cari topik", "Jelajahi graf", "Temukan peluang".
6. Problem statement band on light slate #F1F5F9 background: "Riset Indonesia tersebar seperti pulau. Kami menghubungkannya."
7. Data source logos row (placeholder gray logos) with caption "Data dari OpenAlex dan sumber publikasi Indonesia".
8. CTA section with red primary button "Mulai jelajah gratis".
9. Footer with logo, links, "Dibuat untuk SDG 4, 9, dan 17".
```

---

## Prompt 2: Halaman Jelajah (graf riset) — layar utama

```
[Konteks brand]

Design the main "Jelajah" app screen of Nusagraf, the core knowledge graph explorer.

Layout:
- Left sidebar (240px, white): logo, navigation items with icons: "Beranda", "Jelajah" (active, red soft background), "Peta", "Celah riset", "Tanya", "Pakar", "Tersimpan"; user avatar at bottom.
- Top bar: search input showing "stunting", filters as dropdowns "Tahun: 2015–2025", "Bidang: Kesehatan", "Provinsi: Semua"; right side button "Simpan graf".
- Center canvas (slate #F1F5F9 background): a large interactive force-directed knowledge graph with about 30 nodes. Central large emerald node "Stunting". Red paper nodes, emerald concept nodes, blue method nodes, purple researcher nodes, 2 amber dashed "gap" nodes. Thin gray edges. Short labels next to nodes. Floating legend card bottom-left with node types and checkboxes to filter. Zoom controls bottom-right (+, −, fit). A toggle chip top-left of the canvas: "Tampilkan celah riset".
- Right detail panel (360px, white card): selected node "Prediksi stunting dengan XGBoost" (paper). Show type badge "Paper", year "2022", authors, institution "Institut Teknologi Bandung", "112 sitasi", SINTA journal rank badge "S2", short abstract in 17px reading text, DOI in monospace, list "Terhubung dengan" showing 5 related nodes with colored dots, buttons "Buka paper" (secondary) and "Tanya tentang paper ini" (primary).
- Bottom summary strip with metrics: "48 paper", "126 relasi", "2 potensi celah riset" (amber).
```

---

## Prompt 3: Detail node peneliti (state)

```
[Konteks brand]

Same "Jelajah" screen as before, but the selected node in the right panel is a researcher: "Dr. Maria Ndun, Universitas Nusa Cendana, Kupang". Show avatar initials circle in purple, expertise tags "Gizi masyarakat", "Kesehatan anak", metrics "12 paper", "340 sitasi", "h-index 8", small bar sparkline of papers per year, list of top 3 papers, list "Sering berkolaborasi dengan" with 3 researchers, and buttons "Lihat jaringan" (secondary) and "Hubungi untuk kolaborasi" (primary). In the graph, the researcher node and its neighbors are highlighted while other nodes are faded to 20% opacity.
```

---

## Prompt 4: Nusagraf Peta (peta provinsi)

```
[Konteks brand]

Design the "Peta" screen: research map of Indonesia by province.

- Same left sidebar, "Peta" active.
- Top: topic selector showing "Stunting", year range slider "2015–2025", segmented control "Jumlah paper | Per 1 juta penduduk | Kesenjangan".
- Main area: a large choropleth map of Indonesia with 38 provinces, colored from very light red #FEF2F2 (few papers) to dark red #991B1B (many papers). Java is dark red, East Nusa Tenggara (NTT) and Papua are very pale. A hover tooltip on NTT: "Nusa Tenggara Timur · 14 paper · Prevalensi stunting tinggi · Potensi celah riset" with an amber tag. Color legend bar at the bottom-left.
- Right panel: "Nusa Tenggara Timur" selected. Metric cards "14 paper", "6 peneliti", "3 kampus". A warning-style insight card in amber tint #FFFBEB background: "Riset sedikit dibandingkan besarnya masalah di provinsi ini." List "Kampus aktif" and "Peneliti terkait", and buttons "Lihat celah riset NTT" (primary) and "Lihat di graf" (secondary).
- Below the map: a ranking table "Provinsi dengan riset paling sedikit" with columns provinsi, jumlah paper, prevalensi, skor kesenjangan.
```

---

## Prompt 5: Nusagraf Celah (research gap finder)

```
[Konteks brand]

Design the "Celah riset" (research gap finder) screen.

- Same left sidebar, "Celah riset" active.
- Header: title "Potensi celah riset", subtitle "Kombinasi topik, metode, dan wilayah yang belum banyak diteliti." Topic input "Stunting", filters "Metode", "Wilayah", sort "Skor prioritas".
- Left/main column: list of gap cards. Each card has an amber #D97706 left accent (no rounded corners on that side), a title such as "Machine learning untuk prediksi stunting di daerah 3T", a priority score badge "Skor 92", three small chips (topic, method, region), a one-line AI explanation, mini stats "0 paper ditemukan · Metode dipakai di 120 paper lain · Prevalensi tinggi", and buttons "Lihat bukti" and "Simpan ide".
- Right side: a small matrix heatmap "Topik × Metode" with cells colored by paper count, empty cells highlighted with amber dashed borders.
- A small disclaimer at the bottom in secondary text: "Celah dihitung dari data di Nusagraf. Selalu periksa literatur lain sebelum menyimpulkan."
```

---

## Prompt 6: Detail celah riset (modal / halaman)

```
[Konteks brand]

Design a detail view for one research gap: "Graph neural network untuk deteksi stunting".

Show: title, priority score 88 in a circular gauge in amber, an AI explanation paragraph, section "Kenapa ini peluang" with 3 bullet reasons and data, a small graph snippet showing "Stunting" and "Graph neural network" with an amber dashed missing edge between them, section "Riset terdekat yang sudah ada" listing 3 related papers with year and citation count, section "Pakar yang relevan" with 3 researcher mini cards, and buttons "Tanya Nusagraf tentang ide ini" (primary) and "Ekspor ringkasan" (secondary).
```

---

## Prompt 7: Nusagraf Tanya (chat GraphRAG)

```
[Konteks brand]

Design the "Tanya" screen: an AI research assistant chat with sources.

- Same left sidebar, "Tanya" active. A secondary left list of previous conversations ("Metode prediksi stunting", "Riset banjir rob Pantura", ...).
- Center chat column (max 760px):
  - User message bubble (light slate #F1F5F9 background, right aligned): "Metode apa yang paling akurat untuk prediksi stunting di Indonesia?"
  - AI answer (no bubble, 17px reading text, line-height 1.75): a well-structured answer in Indonesian with inline numbered citations like [1] [2] [3], a short comparison table of methods with accuracy column, and a closing note.
  - Below the answer: source cards row with 3 cited papers (title, authors, year, journal, "Buka" link), each with a red #D81B27 dot.
  - Small action row: copy, regenerate, "Lihat di graf", thumbs up/down.
- Bottom: input box with placeholder "Tanya tentang riset Indonesia...", a microphone icon button for voice input, and a red send button.
- Right panel (320px): "Graf jawaban", a small graph of the papers and concepts used in this answer.
- Empty state variant suggestion chips: "Riset apa yang ada tentang banjir rob?", "Siapa pakar energi terbarukan di Sulawesi?", "Apa celah riset UMKM digital?"
```

---

## Prompt 8: Nusagraf Pakar (jaringan peneliti)

```
[Konteks brand]

Design the "Pakar" screen: find experts and collaborators.

- Search bar "Cari pakar berdasarkan topik", filters "Provinsi", "Kampus", "Bidang".
- Left: a grid of researcher cards (avatar initials, name, institution, province, expertise tags, "24 paper", "h-index 11", button "Lihat profil").
- Right: a collaboration network graph of researchers (purple nodes) clustered by institution, edges thickness = number of co-authored papers, with a highlighted shortest path "Kamu → Dr. A → Dr. B" in red.
- A card "Rekomendasi kolaborator untukmu" with 3 suggested researchers and reason text.
```

---

## Prompt 9: Beranda (dashboard setelah login)

```
[Konteks brand]

Design the logged-in home dashboard of Nusagraf.

- Greeting "Selamat datang kembali, Aldzikra".
- Large search bar.
- Row of 4 metric cards: "Graf tersimpan 6", "Ide riset tersimpan 4", "Percakapan 12", "Topik dipantau 3".
- Section "Tren topik riset Indonesia": a line chart of 4 topics over 2015–2025, with a "naik 300%" amber badge on one topic.
- Section "Celah riset baru untuk topikmu": 3 compact gap cards.
- Section "Lanjutkan": recent graphs and conversations as list rows.
- Small map thumbnail "Peta riset" linking to the map page.
```

---

## Prompt 10: Autentikasi & onboarding

```
[Konteks brand]

Design 2 screens:
1. Login page: split layout. Left half light slate #F8FAFC background with the logo, tagline "Menghubungkan riset Nusantara", and a subtle knowledge graph illustration forming the Indonesian archipelago. Right half white with form: "Masuk ke Nusagraf", email input, password input, primary red button "Masuk", divider "atau", button "Masuk dengan Google", link "Belum punya akun? Daftar".
2. Onboarding step "Apa minat risetmu?": progress indicator step 2 of 3, selectable topic chips in a grid (Kesehatan, Pendidikan, Pertanian, Energi, Lingkungan, Ekonomi, Teknologi, Sosial), selected chips in red tint #FEE2E2 with red #D81B27 border, input "Kampus / institusi", select "Peran" (Mahasiswa, Dosen, Peneliti, Pemerintah daerah, Industri), buttons "Kembali" and "Lanjut".
```

---

## Prompt 11 (opsional): Mode gelap & mobile

```
[Konteks brand]

Create a dark mode version of the "Jelajah" graph screen: background charcoal #1A1412, surface #241C19, border #3B302A, text slate #F1F5F9, primary red lightened to #E8877D, same node colors slightly brighter for contrast.
```

```
[Konteks brand]

Create mobile versions (390px width) of: the landing hero with search, the "Tanya" chat screen, and the "Peta" map screen with a bottom sheet showing the selected province details. Use a bottom navigation bar: Beranda, Jelajah, Peta, Tanya, Profil.
```

---

## Prototype interaktif: alur yang disambungkan

Sambungkan layar di mode prototype Stitch (atau setelah ekspor ke Figma) dengan alur berikut. Alur A adalah skenario demo utama untuk lomba.

### Alur A — Demo utama (±3 menit)

| # | Layar | Aksi (hotspot) | Tujuan |
|---|---|---|---|
| 1 | Landing | Klik chip "Stunting" / tombol "Jelajahi" | Jelajah |
| 2 | Jelajah | Klik node peneliti | Jelajah – detail peneliti (Prompt 3) |
| 3 | Jelajah | Klik menu "Peta" | Peta |
| 4 | Peta | Klik provinsi NTT | Peta – panel NTT |
| 5 | Peta | Klik "Lihat celah riset NTT" | Celah riset |
| 6 | Celah riset | Klik kartu gap pertama / "Lihat bukti" | Detail celah |
| 7 | Detail celah | Klik "Tanya Nusagraf tentang ide ini" | Tanya (jawaban + sumber) |
| 8 | Tanya | Klik kartu sumber / "Lihat di graf" | Jelajah dengan paper tersorot |

Narasi demo: *"Saya peneliti di Kupang yang ingin meneliti stunting..."* → graf nasional → NTT ternyata minim riset → celah riset ML di daerah 3T → tanya metode terbaik → dapat sumber dan calon kolaborator.

### Alur B — Pengguna baru

Landing → "Masuk" → Login → Onboarding minat → Beranda → klik kartu celah riset → Detail celah.

### Alur C — Navigasi umum

Sidebar di semua layar aplikasi: Beranda, Jelajah, Peta, Celah riset, Tanya, Pakar saling terhubung ke layarnya masing-masing.

### Detail interaksi yang perlu dibuat sebagai state/varian

- **Jelajah:** toggle "Tampilkan celah riset" off → on (node amber muncul); hover node → tooltip; node terpilih → node lain pudar.
- **Peta:** hover provinsi → tooltip; klik → panel kanan berganti.
- **Celah riset:** klik "Simpan ide" → toast "Ide disimpan".
- **Tanya:** state kosong (chip saran) → state loading ("Nusagraf sedang menelusuri graf…") → state jawaban.
- **Transisi:** gunakan "instant" atau "dissolve" 200ms; panel kanan bisa "slide in" dari kanan.

---

## Prompt perbaikan (jika hasil kurang pas)

- `Reduce the amount of red. Use red only for the primary button, logo, active nav item and paper nodes.`
- `Make the graph larger and less crowded, with more whitespace between nodes and shorter labels.`
- `Use Plus Jakarta Sans for every text element; only DOI and IDs use JetBrains Mono.`
- `Remove gradients and shadows. Use flat surfaces with 1px #E2E8F0 borders.`
- `Translate all remaining English UI text into Bahasa Indonesia.`
- `Keep the same sidebar, top bar and spacing as the previous Jelajah screen for consistency.`
- `Make the gap nodes amber #D97706 with a dashed outline so they clearly stand out.`
