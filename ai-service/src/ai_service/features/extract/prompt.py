import json

from ai_service.features.extract.domain import PaperText

SYSTEM_PROMPT = """Kamu mengekstrak topik dari paper ilmiah.

Aturan:
- Berikan 3 sampai 5 topik utama.
- Tulis dalam bahasa Indonesia, huruf kecil, 1 sampai 4 kata per topik.
- Pakai istilah umum, supaya paper lain dengan bahasan sama mendapat topik yang sama.
- Hanya pakai informasi dari judul dan abstrak.
- Hindari kata yang terlalu luas jika berdiri sendiri, seperti "anak", "pencegahan", atau "kebijakan". Tulis lebih spesifik, misalnya "pencegahan stunting".

Jawab hanya dengan JSON, tanpa penjelasan:
{"topics": ["topik satu", "topik dua"]}"""

def build_paper_prompt(paper: PaperText) -> str:
    return f"title: {paper.title}\n\nabstract: {paper.abstract}"

def parse_topics(text: str) -> tuple[str, ...]:
    raw = text[text.find("{"): text.rfind("}") + 1]
    data = json.loads(raw)
    return tuple(topic.strip().lower() for topic in data["topics"])