"""
Code Chunker
- Splits code files into overlapping chunks for embedding
"""
from langchain.text_splitter import RecursiveCharacterTextSplitter, Language


LANGUAGE_MAP = {
    "python": Language.PYTHON,
    "javascript": Language.JS,
    "sql": Language.SQL,
}


def chunk_code(code: str, language: str = "python", chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Split code into chunks using language-aware splitter."""
    lang = LANGUAGE_MAP.get(language.lower())

    if lang:
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=lang, chunk_size=chunk_size, chunk_overlap=overlap
        )
    else:
        splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)

    return splitter.split_text(code)
