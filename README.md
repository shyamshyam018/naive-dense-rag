# Knowledge Base Assistant

A versioned learning project that answers questions using a curated set of local documents and cites the passages it used. The aim is to make answers traceable to the provided knowledge base, and to say when the available evidence is insufficient.

## Product definition

**User:** someone who needs quick, source-backed answers from a small collection of team or product documents.

**Input:** a question and a folder of supported documents.

**Output:** an answer grounded in retrieved excerpts, with source names and locations; or an explicit no-evidence response.

**Initial scope:** local documents, command-line interface, inspectable retrieval, no hosted services or secrets. This gives us a safe and understandable foundation before adding an LLM.

## Versions and phases

| Version | Goal | Deliverable | What we learn |
| --- | --- | --- | --- |
| v0.1 | Establish the project and retrieval contract | Python package scaffold, sample knowledge base, setup guide | Project structure, environment, input/output boundaries |
| v0.2 | Read and normalize documents | Load Markdown and text with source metadata | Ingestion and metadata |
| v0.3 | Retrieve relevant passages | Chunking and lexical baseline search | Why retrieval quality matters before generation |
| v0.4 | Generate grounded answers | LLM adapter, evidence-only prompt, citations, abstention | RAG and grounding |
| v0.5 | Evaluate | Curated question set, retrieval and answer metrics | Repeatable quality measurement |
| v0.6 | Serve as an API | FastAPI endpoint, schemas, health check | Service design and integration |
| v1.0 | Make it portfolio-ready | Vector index option, persistence, configuration, logs, docs, demo | Production-minded tradeoffs and deployment path |

Each version gets its own Git commit/tag and a changelog entry. We’ll make a commit after each coherent change; publishing to GitHub requires a configured remote and authentication.

## Repository layout

```text
knowledge-base-assistant/
├── docs/                 # architecture and learning notes
├── knowledge_base/       # example documents (your own files can go here)
├── src/kb_assistant/     # application code
├── tests/                # automated checks added with the relevant phase
├── .gitignore
├── pyproject.toml
└── README.md
```

## VS Code setup

1. Install Python 3.11 or newer and the VS Code **Python** extension.
2. Open this folder in VS Code: `ai-portfolio/knowledge-base-assistant`.
3. Open Terminal → New Terminal, create an environment:
   - Windows PowerShell: `py -3 -m venv .venv`
   - Activate: `.\.venv\Scripts\Activate.ps1`
4. Install the project in editable mode: `python -m pip install -e ".[dev]"`.
5. Choose the `.venv` interpreter with **Python: Select Interpreter** from the Command Palette.
6. Run `python -m kb_assistant`.

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe -m pip install -e ".[dev]"` and run commands with `.\.venv\Scripts\python.exe` directly. No API key is needed for v0.1.

## Git and GitHub

From this directory, initialize and commit locally:

```powershell
git init
git add .
git commit -m "chore: scaffold knowledge base assistant"
```

After creating an empty GitHub repository, connect and publish it:

```powershell
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/knowledge-base-assistant.git
git push -u origin main
```

For each later coherent change: `git add .`, `git commit -m "..."`, then `git push`. Never commit `.env`, credentials, or `.venv`.

## Current milestone

v0.1 is the project contract and runnable scaffold. Next we’ll implement the document loader and lexical retrieval baseline, then inspect its results before adding generation.
