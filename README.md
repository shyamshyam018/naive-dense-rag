# NASA Mars 2020 Knowledge Base Assistant

A local Python RAG project for answering questions from NASA/JPL Mars 2020 PDFs. Version 1 uses dense vector retrieval; the retrieval interface is kept separate so a later version can add BM25, reciprocal rank fusion, and reranking.

## Current milestone: PDF extraction and chunk preview

Put PDFs in `data/raw/`. Run from the project root:

```powershell
python -m src.ingest
```

This first milestone extracts page text, creates overlapping character chunks, and prints source/page metadata with sample text. It does not yet call an LLM or write a Chroma index. Verify the preview before moving to embeddings; scanned/image-only PDFs may need OCR because `pypdf` extracts embedded text but does not perform OCR.

## Data source

The initial corpus is NASA/JPL Mars 2020 material supplied by the project owner. Keep source filenames in chunk metadata and retain the original PDF page number for citations. Check the source's terms before redistributing PDFs.

## Planned versions

- V1: PDF ingestion, overlapping chunks, Sentence Transformers dense embeddings, persistent ChromaDB, Gemini grounded answers, CLI citations and latency.
- V2: BM25 + dense retrieval + reciprocal rank fusion + cross-encoder reranking, evaluated on the same question set.

## Local setup

Use Python 3.12, create/activate `.venv`, then `python -m pip install -r requirements.txt`. Store `GOOGLE_API_KEY` in `.env`; never commit that file. The local Chroma index is generated under `chroma_db/` and is ignored by Git.
