# Learning plan

## v0.1: project contract

The project takes a user question and a curated document collection, then returns a source-backed answer or an abstention when evidence is missing. The first runnable milestone is deliberately dependency-light. A lexical retrieval baseline will make it possible to inspect which evidence was selected before generation is introduced.

## Quality principles

- Preserve source identity and location through every pipeline stage.
- Separate loading, chunking, retrieval, generation, and API concerns.
- Keep evaluation questions and expected evidence in version control.
- Make model, embedding, and storage choices replaceable behind small interfaces.
