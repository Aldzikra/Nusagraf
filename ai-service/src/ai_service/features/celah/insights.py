import json
import logging
import re

from ai_service.features.celah.domain import GapInsight, RankedGap

logger = logging.getLogger(__name__)

INSIGHT_SYSTEM_PROMPT = """Kamu asisten riset yang menilai calon celah penelitian di Indonesia.

Kamu menerima topik utama dan daftar subtopik beserta jumlah papernya di OpenAlex. Skor tinggi berarti subtopik itu ramai diteliti, tapi jarang dibahas bersama topik utama.

Tugas:
- Gabungkan subtopik yang satu tema, misalnya "karies gigi" dan "kesehatan mulut".
- Buang subtopik yang tidak punya hubungan masuk akal dengan topik utama.
- Pilih paling banyak 5 tema yang paling layak diteliti.

Aturan:
- Salin nama subtopik persis seperti di daftar.
- Jangan menulis angka apa pun. Angka sudah ditampilkan terpisah.
- Jangan menulis "belum pernah diteliti". Tulis "masih jarang dibahas".
- Jelaskan hubungannya sebagai kemungkinan, bukan fakta yang sudah terbukti.
- Pilih 3 sampai 5 tema yang paling layak diteliti. Utamakan penerapan yang konkret.
- Alasan dan arah riset masing-masing 1 sampai 2 kalimat, dalam bahasa Indonesia yang mudah dipahami.

Jawab hanya dengan JSON, tanpa penjelasan:
{"insights": [{"title": "Kesehatan gigi", "topics": ["karies gigi", "kesehatan mulut"], "reason": "...", "direction": "..."}]}"""


def build_insight_prompt(topic: str, gaps: list[RankedGap]) -> str:
    lines = [
        f"- {gap.name}: skor {gap.score}, sendiri {gap.alone}, bersama topik utama {gap.both}"
        for gap in gaps
    ]
    return f"Topik utama: {topic}\n\nSubtopik:\n" + "\n".join(lines)


def parse_insights(text: str) -> list[GapInsight]:
    insights = []
    for raw in re.findall(r"\{[^{}]*\}", text):
        try:
            item = json.loads(raw)
            insights.append(
                GapInsight(
                    title=item["title"],
                    topics=tuple(item["topics"]),
                    reason=item["reason"],
                    direction=item["direction"],
                )
            )
        except (json.JSONDecodeError, KeyError):
            logger.warning("skip broken insight from llm: %s", raw)
    return insights