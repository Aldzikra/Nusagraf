import json
import logging

from ai_service.shared.llm.ports import LLMClient

logger = logging.getLogger(__name__)

MAX_ATTEMPTS = 5

TERMS_SYSTEM_PROMPT = """Kamu menyiapkan kata kunci untuk mencari paper ilmiah tentang satu topik.

Tulis 3 sampai 6 istilah yang artinya sama dengan topik itu dan lazim dipakai di judul atau abstrak:
- istilah bahasa Indonesia
- istilah bahasa Inggris, dalam bentuk tunggal dan jamak jika keduanya lazim
- sinonim yang umum, jika ada

Aturan:
- Jangan memperluas atau mempersempit arti topik.
- Jangan pakai singkatan yang punya banyak arti.
- Jangan pakai singkatan, misalnya "AI", karena bisa punya banyak arti.

Jawab hanya dengan JSON, tanpa penjelasan:
{"terms": ["sampah plastik", "limbah plastik", "plastic waste", "plastic wastes"]}"""


def parse_terms(text: str) -> list[str]:
    raw = text[text.find("{"): text.rfind("}") + 1]
    try:
        return [term.replace('"', "").strip() for term in json.loads(raw)["terms"]]
    except (json.JSONDecodeError, KeyError):
        return []


class TermService:
    def __init__(self, llm: LLMClient) -> None:
        self._llm = llm

    def find(self, topic: str) -> list[str]:
        for attempt in range(1, MAX_ATTEMPTS + 1):
            terms = parse_terms(self._llm.complete(f"Topik: {topic}", TERMS_SYSTEM_PROMPT) or "")
            if terms:
                return [topic] + [term for term in terms if term.lower() != topic.lower()]
            logger.warning("no terms from llm, attempt %d", attempt)
        return [topic]