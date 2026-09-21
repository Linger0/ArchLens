# ArchLens Agent Instructions

## Project

ArchLens is a paper and patent reading project. Its outputs are Markdown notes generated from source documents, with separate workflows for research papers and patents.

## Layout

- `source-papers/`: source PDFs for research papers.
- `source-patents/`: source PDFs for patents.
- `agents/paper-read.md`: subagent for paper reading.
- `agents/patent-read.md`: subagent for patent reading.
- `artifacts/`: MinerU intermediate Markdown, JSON, images, and other extraction resources.
- `reading-notes/`: final Markdown reading notes.
- `.agents/skills/paper-patent-reading/SKILL.md`: workflow for MinerU extraction, subagent reading, and note generation.

## Working Rules

- Use the relevant prompt to create subagents when analyzing a source document.
- Keep MinerU intermediate results under `artifacts/` and preserve image resources referenced by extracted Markdown.
- Write final notes under `reading-notes/` using the source PDF basename.
- When a paper-reading task is delegated to a subagent, wait for the subagent to finish the job.
