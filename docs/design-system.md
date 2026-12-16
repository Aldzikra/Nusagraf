# Design System Nusagraf

Nusagraf memakai identitas visual **Socialabs**: merah Socialabs sebagai warna utama, netral slate, dan Plus Jakarta Sans.

> Sumber: palet disusun dari warna yang paling sering dipakai di kode frontend Socialabs. Socialabs belum punya file token khusus; nilai slate, red, emerald, dan lainnya mengikuti palet bawaan Tailwind (Tailwind v4 menyimpannya dalam oklch, hex di sini adalah padanan yang sangat dekat). Hanya `#D81B27` dan warna hover-nya yang merupakan warna khusus Socialabs.

## Prinsip

1. **Merah itu langka.** Merah hanya untuk aksi utama, logo, fokus, dan hal yang perlu ditonjolkan.
2. **Konten di atas dekorasi.** Riset adalah bintangnya; UI tetap tenang dan rapi.
3. **Warna punya makna.** Setiap warna mewakili satu kategori yang konsisten di seluruh aplikasi.
4. **Aksesibel.** Kontras teks minimal WCAG AA (4.5:1).

## Warna utama: merah Socialabs

| Token | Hex | Penggunaan |
|---|---|---|
| `primary` | `#D81B27` | Tombol utama, aksen, border fokus, logo, node paper |
| `primary-hover` | `#B81622` | Hover tombol utama |
| `primary-active` | `#B3121D` | Tombol ditekan |
| `primary-50` | `#FEF2F2` | Latar badge, hover ringan |
| `primary-100` | `#FEE2E2` | Latar kartu/item terpilih |

## Netral (slate)

| Token | Hex | Penggunaan |
|---|---|---|
| `slate-50` | `#F8FAFC` | Latar halaman |
| `slate-100` | `#F1F5F9` | Latar sekunder, kanvas graf |
| `slate-200` | `#E2E8F0` | Border, garis relasi graf |
| `slate-400` | `#94A3B8` | Placeholder, ikon |
| `slate-500` | `#64748B` | Teks sekunder, metadata |
| `slate-700` | `#334155` | Teks isi |
| `slate-900` | `#0F172A` | Judul, teks utama |
| `slate-950` | `#020617` | Teks paling gelap, latar mode gelap |

Permukaan kartu: putih `#FFFFFF`.

## Warna status

| Peran | Hex |
|---|---|
| Sukses | `#059669` (emerald-600), varian terang `#10B981` |
| Error | `#DC2626` (red-600), varian terang `#EF4444` |
| Info | `#2563EB` (blue-600) |
| Peringatan | `#D97706` (amber-600) |

Error memakai red-600, bukan `primary`, dan selalu disertai ikon agar tidak tertukar dengan aksi utama.

## Warna aksen chart

Urutan seri chart: `#3B82F6`, `#A855F7`, `#EC4899`, `#F97316`, `#14B8A6`, `#06B6D4`, `#EAB308`, `#8B5CF6`.

## Proporsi 60-30-10

- **60%** netral terang (slate-50, slate-100, putih)
- **30%** teks dan elemen gelap (slate-500 sampai slate-900)
- **10%** merah `#D81B27`

## Warna node graf

Diambil dari palet Socialabs supaya tetap satu keluarga:

| Jenis node | Warna |
|---|---|
| Paper | `#D81B27` (primary) |
| Konsep | `#059669` (emerald) |
| Metode | `#2563EB` (blue) |
| Peneliti | `#A855F7` (purple) |
| Kampus / institusi | `#14B8A6` (teal) |
| Potensi celah riset | `#D97706` (amber), garis putus-putus |

Relasi biasa memakai `slate-200`; relasi celah memakai amber putus-putus. Node yang tidak terpilih memudar ke opacity 20%.

## Peta provinsi (choropleth)

Gradasi merah Tailwind untuk kepadatan riset: `#FEF2F2` → `#FEE2E2` → `#FCA5A5` → `#EF4444` → `#D81B27` → `#991B1B`. Provinsi yang jarang diteliti tampak pucat. Provinsi tanpa data: `slate-100`.

## Mode gelap

| Elemen | Mode terang | Mode gelap |
|---|---|---|
| Latar | `#F8FAFC` | `#020617` |
| Permukaan kartu | `#FFFFFF` | `#0F172A` |
| Border | `#E2E8F0` | `#334155` |
| Teks utama | `#0F172A` | `#F8FAFC` |
| Teks sekunder | `#64748B` | `#94A3B8` |
| Primary | `#D81B27` | `#EF4444` |

## Kontras yang perlu dijaga

- Teks putih di atas `#D81B27`: lolos AA untuk teks tombol
- `slate-500` di atas putih: lolos AA untuk teks biasa
- `slate-400` hanya untuk placeholder dan ikon, bukan teks penting

## Token Tailwind v4

Taruh di `web/src/index.css`:

```css
@import "tailwindcss";

@theme {
  --color-primary: #D81B27;
  --color-primary-hover: #B81622;
  --color-primary-active: #B3121D;
  --color-primary-50: #FEF2F2;
  --color-primary-100: #FEE2E2;

  --color-node-paper: #D81B27;
  --color-node-concept: #059669;
  --color-node-method: #2563EB;
  --color-node-researcher: #A855F7;
  --color-node-institution: #14B8A6;
  --color-node-gap: #D97706;

  --font-sans: "Plus Jakarta Sans", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;

  --radius-card: 12px;
}
```

Netral, status, dan aksen chart cukup memakai kelas bawaan Tailwind: `bg-slate-50`, `text-slate-500`, `border-slate-200`, `text-emerald-600`, `text-red-600`, `text-blue-600`, `text-amber-600`.

Contoh: `bg-primary hover:bg-primary-hover text-white`, `focus:border-primary`, `bg-primary-50 text-primary`.

## Komponen dasar

- **Button primary:** `bg-primary hover:bg-primary-hover text-white rounded-lg`
- **Button secondary:** `border border-primary text-primary hover:bg-primary-50`
- **Button ghost:** `text-slate-700 hover:bg-slate-100`
- **Input:** `border-slate-200 focus:border-primary placeholder:text-slate-400`
- **Badge:** `bg-primary-50 text-primary`; badge celah riset `bg-amber-50 text-amber-700`
- **Card:** `bg-white border border-slate-200 rounded-xl`
- **Item terpilih:** `bg-primary-100`

## Logo

- Simpul-simpul yang terhubung membentuk huruf **N**
- Simpul berwarna `#D81B27`, satu simpul aksen amber `#D97706`
- Wordmark "Nusagraf" memakai Plus Jakarta Sans bold, warna `slate-900`
