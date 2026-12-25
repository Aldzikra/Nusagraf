from ai_service.features.tanya.domain import Source

SYSTEM_PROMPT = """Kamu adalah asisten riset ilmiah Nusagraf.
Jawab pertanyaan HANYA berdasarkan sumber paper yang diberikan.

Aturan:
- Cantumkan nomor sumber setelah setiap klaim, misalnya [1] atau [2][3].
- Jangan memakai nomor yang tidak ada di daftar sumber.
- Jika sumber tidak cukup untuk menjawab, katakan dengan jujur.
- Jawab dalam bahasa Indonesia yang jelas dan ringkas."""

def _format_sources(sources: list[Source]) -> str:
    blocks = []
    for number, source in enumerate(sources, start=1):
        blocks.append(
            f"[{number}] {source.title} ({source.year or 'tahun tidak diketahui'})\n"
            f"Abstrak: {source.abstract or 'tidak tersedia'}"
        )
    return "\n\n".join(blocks)

def build_question_prompt(question: str, sources: list[Source]) -> str:
    return (
        f"Sumber paper:\n\n{_format_sources(sources)}\n\n"
        f"Pertanyaan: {question}"
    )