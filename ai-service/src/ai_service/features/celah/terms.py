import json
import logging
import re

from ai_service.features.celah.domain import SubTopic

logger = logging.getLogger(__name__)

TERMS_SYSTEM_PROMPT = """Kamu menyiapkan kata kunci pencarian paper ilmiah.

Untuk tiap topik di daftar, tulis 2 sampai 6 istilah yang lazim dipakai di judul atau abstrak:
- istilah bahasa Indonesia
- istilah bahasa Inggris
- sinonim yang umum, jika ada

Aturan:
- Salin nama topik persis seperti di daftar.
- Lewati topik yang berupa metode atau desain penelitian, misalnya "cross sectional", "case control", atau "tinjauan pustaka".
- Istilah harus spesifik. Jangan pakai singkatan yang punya banyak arti.
- Lewati topik yang terlalu umum jika berdiri sendiri, misalnya "pengetahuan", "kebijakan", "edukasi", "sikap", "teknologi", atau "sosialisasi".
- Pencarian mencocokkan kata persis. Untuk istilah bahasa Inggris, tulis bentuk tunggal dan jamaknya jika keduanya lazim.
- Lewati topik yang artinya sama dengan topik utama.
- Kalau ragu apakah sebuah topik konkret bisa diterapkan pada topik utama, pertahankan.
- Lewati bidang luas yang berdiri sendiri dan tidak khas untuk topik utama, misalnya "umkm", "digital marketing", atau "media pembelajaran". Pertahankan penerapan yang konkret, misalnya "cold storage" atau "hidroponik".

Jawab hanya dengan JSON, tanpa penjelasan:
{"subtopics": [{"name": "pestisida", "terms": ["pestisida", "pesticide", "pesticides"]}]}
"""


def build_terms_prompt(names: list[str], main_topic: str = "") -> str:
    return f"Topik utama: {main_topic}\n\nDaftar topik:\n" + "\n".join(f"- {name}" for name in names)


def parse_terms(text: str) -> list[SubTopic]:
    subtopics = []
    for raw in re.findall(r"\{[^{}]*\}", text):
        try:
            item = json.loads(raw)
            subtopics.append(SubTopic(name=item["name"], terms=tuple(item["terms"])))
        except (json.JSONDecodeError, KeyError):
            logger.warning("skip broken terms from llm: %s", raw)
    return list({sub.name: sub for sub in subtopics}.values())

