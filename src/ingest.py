from dataclasses import dataclass
from pathlib import Path
from pypdf import PdfReader

@dataclass(frozen=True)
class TextChunk:
    text: str
    source: str
    page: int
    chunk_index: int

def load_pdf_pages(pdf_path: Path) -> list[tuple[int, str]]:
    reader = PdfReader(str(pdf_path))
    pages: list[tuple[int, str]] = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if text : 
            pages.append((page_number, text))
    return pages

def split_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 150
) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size")
    clean_text = " ".join(text.split())
    chunks: list[str] = []
    start = 0
    while start < len(clean_text):
        end = min(start + chunk_size, len(clean_text))
        if end < len(clean_text):
            space_position = clean_text.rfind(
                " ",
                start + chunk_size // 2,
                end,
            )
            if space_position > start:
                end = space_position

        chunk = clean_text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(clean_text):
            break
        start = end - overlap
    return chunks

def load_and_chunk(
        pdf_paths: list[Path],
        chunk_size: int = 1000,
        overlap: int = 150,
) -> list[TextChunk]:
    all_chunks: list[TextChunk] = []

    for pdf_path in pdf_paths:
        if not pdf_path.is_file():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        pages = load_pdf_pages(pdf_path)

        for page_number, page_text in pages:
            page_chunks = split_text(
                page_text,
                chunk_size=chunk_size,
                overlap=overlap,
            )

            for chunk_index, chunk_text in enumerate(page_chunks):
                all_chunks.append(
                    TextChunk(
                        text=chunk_text,
                        source=pdf_path.name,
                        page=page_number,
                        chunk_index=chunk_index,
                    )
                )

    return all_chunks

def main() -> None:
    raw_directory = Path("data/raw")
    pdf_paths = sorted(raw_directory.glob("*.pdf"))
    if not pdf_paths:
         raise SystemExit(f"No PDF files found in {raw_directory.resolve()}")
    chunks = load_and_chunk(pdf_paths)
    print(f"Found {len(pdf_paths)} PDF file(s).")
    print(f"Created {len(chunks)} text chunk(s).")
    for chunk in chunks[:5]:
        print()
        print(
            f"Source: {chunk.source} | "
            f"Page: {chunk.page} | "
            f"Chunk: {chunk.chunk_index}"
        )
        print(chunk.text[:400])


if __name__ == "__main__":
    main()