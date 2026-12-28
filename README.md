# Backup & DR Operations Copilot

An AI-assisted, read-only copilot for backup and disaster-recovery operations. It answers operational questions and helps triage backup failures using a curated knowledge base of sanitised runbooks written from real enterprise backup experience (Commvault, Rubrik, NetBackup, Druva, Azure Backup, AWS EC2/AMI restores).

**Current status:** Day 1 complete — five sanitised operational runbooks are in `runbooks/`. Next step: a Python reader/search tool over the runbooks, followed by chunking, embeddings and grounded retrieval.

## Why this project
Backup teams handle repetitive failure triage under time pressure: media agent outages, snapshot failures, tape rotation issues, restore requests. This copilot retrieves the relevant runbook procedure and explains the next steps with sources, so an engineer can act faster and consistently. It is read-only by design: it advises, it never executes changes.

## Planned Architecture
1. Runbooks (Markdown) are split into chunks and embedded into a local vector store (Chroma/FAISS).
2. A user question is embedded and matched against the runbook chunks.
3. The most relevant chunks are passed to an LLM with a strict instruction to answer only from the retrieved runbooks and cite them.
4. Each answer is logged with token/cost tracking, and a small evaluation set of test questions is used to check answer quality.

## Knowledge base (runbooks/)
- 01 — Backup job failed: media agent unreachable
- 02 — EC2 AMI restore failed: IP address clash
- 03 — Tape rotation / auxiliary copy jobs waiting
- 04 — VM backup snapshot failure (on-prem quiesce, Azure VSS)
- 05 — Druva inSync restore: laptop / OneDrive files

All runbooks are sanitised: no client names, server names, or environment-specific data.

## Planned Tech stack
- Python
- LLM API with retrieval-augmented generation (RAG)
- Chroma/FAISS vector store (local, free)
- Docker
- Evaluation set + cost logging

## Safety principles
- Read-only: no execution of backup, restore, or infrastructure changes.
- Grounded answers only: if the runbooks do not cover a question, the copilot says so instead of guessing.
- Sanitised knowledge base: no client or environment data.
- Approvals preserved: procedures that need owner/HR/team approval keep those steps explicit.

## Roadmap
- [x] Sanitised runbook knowledge base
- [ ] Python runbook reader and keyword search
- [ ] Chunking + embeddings + vector store
- [ ] Retrieval + grounded answering with citations
- [ ] Evaluation set (15–20 questions) and failure review
- [ ] Token/cost tracking
- [ ] Docker packaging and demo

## Author
Rithish Kannan J — Backup Administrator building toward cloud infrastructure / DevOps engineering.
