from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer
from src.ingest import TextChunk, load_and_chunk

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

CHROMA_PATH = Path("chroma_db")

COLLECTION_NAME = "mars_2020_documents"


def load_embedding_model() -> SentenceTransformer:
    return SentenceTransformer(EMBEDDING_MODEL_NAME)


def get_collection():
    """Open or create the persistent ChromaDB collection."""
    client = chromadb.PersistentClient(path=str(CHROMA_PATH))

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )


def build_index() -> int:
    pdf_paths = sorted(Path("data/raw").glob("*.pdf"))
    if not pdf_paths:
        raise FileNotFoundError("No PDF files found in data/raw")

    chunks = load_and_chunk(pdf_paths)
    if not chunks:
        raise ValueError("PDFs were found, but no extractable text was produced")

    model = load_embedding_model()
    collection = get_collection()

    documents = [chunk.text for chunk in chunks]
    embeddings = model.encode(
        documents,
        normalize_embeddings=True,
        show_progress_bar=True,
    ).tolist()

    ids = [
        f"{chunk.source}::page-{chunk.page}::chunk-{chunk.chunk_index}"
        for chunk in chunks
    ]

    metadatas = [
        {
            "source": chunk.source,
            "page": chunk.page,
            "chunk_index": chunk.chunk_index,
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    return len(chunks)


def search(question: str, top_k: int = 5) -> list[dict]:
    if not question.strip():
        raise ValueError("Question must not be empty")
    if top_k < 1:
        raise ValueError("top_k must be at least 1")

    collection = get_collection()
    if collection.count() == 0:
        raise RuntimeError("The vector index is empty. Run the index command first.")

    model = load_embedding_model()
    query_embedding = model.encode(
        [question],
        normalize_embeddings=True,
    )[0].tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    matches: list[dict] = []
    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        matches.append(
            {
                "text": document,
                "source": metadata["source"],
                "page": metadata["page"],
                "chunk_index": metadata["chunk_index"],
                "distance": distance,
            }
        )

    return matches


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Index or search Mars 2020 PDFs.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("index", help="Embed PDFs and save the ChromaDB index")

    search_parser = subparsers.add_parser("search", help="Search the vector index")
    search_parser.add_argument("question", help="Question to search for")
    search_parser.add_argument("--top-k", type=int, default=5)

    args = parser.parse_args()

    if args.command == "index":
        count = build_index()
        print(f"Indexed {count} chunk(s) in {CHROMA_PATH}.")
    elif args.command == "search":
        for rank, match in enumerate(search(args.question, args.top_k), start=1):
            print(
                f"\n#{rank} {match['source']} — page {match['page']} "
                f"(cosine distance: {match['distance']:.4f})"
            )
            print(match["text"])


if __name__ == "__main__":
    main()