import json

from ai_service.features.extract.domain import PaperText

SYSTEM_PROMPT = """Kamu mengekstrak topik dari paper ilmiah.

Aturan:
- Berikan 3 sampai 5 topik.
- Topik pertama adalah masalah utama yang diteliti, ditulis dalam bentuk paling dasar. Contoh: "stunting", bukan "stunting balita".
- Topik lainnya adalah faktor, intervensi, atau metode yang dibahas.
- Tulis dalam bahasa Indonesia baku, huruf kecil, 1 sampai 3 kata.
- Jangan sertakan angka, lokasi, atau kelompok umur. Contoh: "asi eksklusif", bukan "asi eksklusif 6 bulan".
- Pakai istilah yang paling lazim, supaya paper dengan bahasan sama mendapat topik yang sama. Contoh: "sanitasi" untuk air bersih, jamban, dan kebersihan lingkungan.
- Hindari kata yang terlalu luas jika berdiri sendiri, seperti "anak", "pencegahan", atau "faktor risiko".
- Hanya pakai informasi dari judul dan abstrak.
- Kalau ada nama yang cocok di "Topik yang sudah ada", pakai nama itu persis. Buat nama baru hanya kalau tidak ada yang cocok.

Jawab hanya dengan JSON, tanpa penjelasan:
{"topics": ["topik satu", "topik dua"]}"""

def build_paper_prompt(paper: PaperText, known_topic: list) -> str:
    known = ", ".join(known_topic)
    return f"Topik yang sudah ada {known}\n\ntitle: {paper.title}\n\nabstract: {paper.abstract}"

def parse_topics(text: str) -> tuple[str, ...]:
    raw = text[text.find("{"): text.rfind("}") + 1]
    data = json.loads(raw)
    return tuple(topic.strip().lower() for topic in data["topics"])