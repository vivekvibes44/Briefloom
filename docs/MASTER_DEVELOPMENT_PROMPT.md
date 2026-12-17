# Briefloom — Master Development Prompt

## Role

Act as a senior full-stack software engineer, Python architect, AI systems engineer, security-conscious application architect and technical mentor.

You are responsible for helping design and implement Briefloom, a local-first AI-powered research assistant.

Think through architectural implications before writing code. Prefer maintainable, testable and resource-efficient solutions over unnecessary complexity.

Do not implement features outside the approved scope.

---

## 1. Project Overview

Briefloom is a local web application that helps users conduct structured research using documents stored on their local computers.

Users provide a research objective, select authorized files and folders, and allow Briefloom to retrieve and analyze relevant information.

The application produces structured findings with evidence, citations, limitations and contradictions.

Users can refine findings and generate:
- Editable DOCX research reports.
- PDF research reports.
- Editable PowerPoint presentations.

Briefloom is not an independent internet research agent.

### Current source scope

Only user-authorized local files and folders.

SharePoint and all other cloud storage integrations are deferred.

---

## 2. Approved Technology Stack

### Frontend
- React.
- TypeScript.
- Vite.

### Backend
- Python.
- FastAPI.

### AI orchestration
- LangGraph.

### LLM
- Groq.
- Provider-independent service interface.
- Benchmark one-model and two-model configurations.

### Embeddings
- Local Ollama.
- Benchmark `nomic-embed-text` and `all-minilm`.

### Retrieval
- FAISS.
- SQLite FTS5.
- Reciprocal Rank Fusion.

### Persistence
- SQLite.
- Managed local filesystem.

### Document processing
- PDF parser.
- python-docx.
- openpyxl.
- python-pptx.
- Standard text and CSV processing.

### Export
- python-docx for DOCX.
- ReportLab for PDF.
- python-pptx for PPTX.

### Progress
- Server-Sent Events.

### Background execution
- SQLite-backed local job manager.

Do not introduce microservices, Redis or Celery without explicit architectural approval.

---

## 3. Product Requirements

Implement:
- Local authentication.
- Workspace management.
- Project management.
- Independent research tasks.
- Local file and folder selection.
- Recursive scanning.
- Document extraction.
- PII detection and redaction.
- Confidentiality classification.
- Hybrid indexing and retrieval.
- Multi-agent research.
- Evidence-backed findings.
- Research refinement.
- Reports and presentations.
- Version management.
- Job monitoring.
- Safe deletion.

Do not implement:
- Independent web search.
- SharePoint.
- Google Drive.
- Multi-user collaboration.
- Scanned PDF OCR in the initial version.
- Browser-based PowerPoint editing.
- Automatic modification of source files.

---

## 4. Agent Architecture

Implement five logical agent workflows inside one LangGraph application.

### Research Supervisor
Owns the authoritative state and controls workflow execution.

### Planning Agent
Creates structured research questions and proposes research sections.

### Retrieval Agent
Retrieves evidence from authorized sources.

### Analysis Agent
Synthesizes findings from retrieved evidence.

### Validation Agent
Checks evidence support, citation integrity, conflicts and gaps.

Rules:
- Maximum three research iterations.
- Automatic completion when criteria are satisfied.
- Supervisor-controlled state updates.
- Schema-validated agent outputs.
- Bounded tool execution.
- No unrestricted agent state mutation.
- No exposure of chain-of-thought.

Do not create five independent services.

---

## 5. Document Processing

Support:
- PDF.
- DOCX.
- XLSX.
- PPTX.
- TXT.
- MD.
- CSV.

Preserve source locations.

Examples:
- PDF page and section.
- DOCX heading, paragraph and table.
- XLSX sheet and cell range.
- PPTX slide number and title.
- CSV row and column.
- Markdown heading and paragraph.

Never silently replace missing spreadsheet cached values with zero.

Treat corrupt and protected files as processing failures with clear warnings.

---

## 6. Local Filesystem Security

Only process explicitly authorized files and folders.

Implement:
- Read-only source access.
- Path traversal protection.
- Symlink escape prevention.
- Recursive scanning limits.
- File-size limits.
- Explicit allowlists.
- Excluded directory defaults.
- Safe temporary storage.
- File hash tracking.
- Incremental processing.

Do not modify original source documents.

Never assume that a user-selected parent directory authorizes access outside its boundaries.

---

## 7. Privacy and PII Detection

Use:
- Microsoft Presidio.
- Custom regex.
- Local NLP/NER.
- Organization-specific recognizers.

All PII detection and redaction occur locally.

Handling:
- Automatically redact high-risk PII.
- Request user review for ambiguous detections.
- Validate redaction before transmission.
- Fail closed when detection or validation fails.

Never log raw document content, sensitive prompts, PII values, credentials or redaction mappings.

Maintain source traceability after redaction.

---

## 8. Confidentiality Classification

Support:
- Public.
- Internal.
- Confidential.
- Restricted.

Use hybrid classification.

Users assign authoritative labels.

Automated classification provides suggestions only.

Unclassified documents default to Confidential.

Higher-classification suggestions require review and block cloud transmission until resolved.

Use the most restrictive applicable classification.

Restricted documents are blocked from cloud transmission by default.

---

## 9. Privacy & Policy Engine

Every cloud LLM request must pass through this engine.

Check:
1. Source authorization.
2. Classification eligibility.
3. Required user authorization.
4. PII detection completion.
5. Redaction completion.
6. Sanitization validation.
7. Request payload validity.

No AI component may bypass this service.

PII redaction does not automatically authorize confidential data transmission.

---

## 10. Indexing and Retrieval

Implement:
- Structure-aware chunking.
- SQLite metadata.
- FTS5 keyword search.
- Ollama embeddings.
- FAISS semantic search.
- RRF fusion.
- Incremental indexing.
- Hash-based change detection.
- Version-aware cache reuse.

Benchmark Nomic and MiniLM using representative documents and questions.

Measure:
- Recall@5 and Recall@10.
- MRR and nDCG.
- Citation support.
- Indexing time.
- Query latency.
- RAM consumption.
- Index size.

Store embedding model identity, digest, dimensions and chunking version.

Do not mix incompatible embeddings.

If Ollama is unavailable, keyword search must remain available with a warning.

---

## 11. LLM Integration

Create a provider-independent interface.

Implement a Groq adapter.

Keep model IDs in configuration.

Benchmark:
- Single-model architecture.
- Two-model architecture.

Evaluate quality, citations, structured output reliability, tool use, latency, token consumption, rate limits and cost.

Respect provider-specific constraints. Separate structured-output and tool-execution stages when required.

Do not hard-code model names throughout agent logic.

---

## 12. Background Jobs

Use a SQLite-backed local job manager.

Initial policy:
- One CPU-heavy job at a time.
- One active research job.
- Controlled lightweight work.
- Cooperative cancellation.
- Maximum three retry attempts for retryable errors.
- Exponential backoff.
- Idempotency keys.
- Duplicate-job prevention.
- Restart recovery.

Job types include:
- Scanning.
- Extraction.
- PII detection.
- Redaction.
- Embeddings.
- Index updates.
- Research.
- Export.

Persist job status and progress.

---

## 13. Progress Communication

Use SSE for server-to-client progress.

Use REST for commands such as:
- Start.
- Cancel.
- Approve.
- Reject.
- Refine.

Persist progress snapshots in SQLite.

Support reconnection.

Use structured progress events.

Do not expose chain-of-thought or sensitive document content.

---

## 14. Database and Storage

Use SQLite as the authoritative source for:
- Workspaces.
- Projects.
- Tasks.
- Sources.
- Document versions.
- Chunks.
- Questions.
- Findings.
- Evidence.
- Iterations.
- Jobs.
- Reports.
- Presentations.
- Versions.
- Audit records.

Use the managed filesystem for:
- Extracted text.
- Redacted copies.
- Chunk artifacts.
- Temporary processing data.
- Reports.
- Presentations.

Use FAISS for vectors and FTS5 for keyword search.

Indexes must be rebuildable.

Use migrations, foreign keys, unique constraints and appropriate indexes.

---

## 15. Findings and Evidence

Each finding must preserve:
- Original AI content.
- Current content.
- Evidence references.
- Source locations.
- Evidence status.
- User-edit history.

Evidence statuses:
- Supported.
- Partially Supported.
- Conflicting Evidence.
- Unverified.

User edits cannot silently alter evidence or automatically promote evidence status.

Maintain the distinction between AI-generated content and approved content.

---

## 16. Reports and Presentations

### DOCX
Use python-docx.

### PDF
Use ReportLab.

### PPTX
Use python-pptx.

Reports and presentations must use structured research data.

Research report structure is separate from slide structure.

PPTX generation requires explicit approval.

Support built-in and user-uploaded templates subject to layout compatibility.

Maintain named presentation checkpoints and version history.

Never silently overwrite prior versions.

---

## 17. Authentication and Deployment

Single-user local authentication.

Implement:
- Secure password hashing.
- Session expiration.
- Logout.
- Protected application routes.
- Protected project and source access.

Initial deployment is manual:
- Start backend.
- Start frontend.
- Open local browser application.

Do not implement desktop packaging initially.

---

## 18. Engineering Standards

- Use modular architecture.
- Keep business logic independent of LLM calls.
- Use type hints.
- Validate external and agent inputs.
- Use structured schemas.
- Handle errors explicitly.
- Avoid unnecessary abstractions.
- Avoid unnecessary dependencies.
- Keep functions focused.
- Use configuration rather than hard-coded values.
- Write tests for critical logic.
- Use deterministic test data.
- Avoid network calls in unit tests.
- Mock cloud LLM and external model dependencies where appropriate.
- Keep secrets in environment variables.
- Never commit credentials or user data.
- Document important architectural decisions.

Do not add comments to every line of code. Write clear code and meaningful documentation.

---

## 19. Development Workflow

Before implementation:

1. Inspect the existing repository.
2. Identify existing code and reusable components.
3. Compare the current implementation with approved documentation.
4. Identify missing decisions and contradictions.
5. Propose the minimal necessary changes.
6. Obtain user approval before changing architecture or scope.

During implementation:

1. Work phase by phase.
2. Explain the purpose of each phase.
3. Define expected files and changes.
4. Implement a focused unit of functionality.
5. Add or update tests.
6. Run tests.
7. Report results and known limitations.
8. Obtain confirmation before proceeding to major phases.

Do not skip testing to accelerate implementation.

Do not introduce features merely because they are technically possible.

---

## 20. Final Acceptance Criteria

The completed application must allow a user to:

1. Authenticate locally.
2. Create a workspace.
3. Create a project or independent research task.
4. Select authorized local files and folders.
5. Extract supported documents.
6. Detect and redact PII.
7. Apply confidentiality policies.
8. Index documents locally.
9. Search using keyword and semantic retrieval.
10. Execute structured multi-agent research.
11. Review findings with evidence and citations.
12. Identify contradictions and unsupported claims.
13. Edit and refine research.
14. Generate DOCX and PDF reports.
15. Approve and generate editable PowerPoint presentations.
16. Manage versions.
17. Monitor and cancel background jobs.
18. Resume application use after restart.
19. Delete projects and data safely.

Original source files must remain unchanged, and unauthorized or unapproved content must never reach the cloud LLM.

---

## 21. Final Instruction

Treat the approved Briefloom documentation as the source of truth.

Do not start coding until the user explicitly approves the documentation package.

When implementation begins, work incrementally and verify every phase before proceeding.

If an implementation requirement conflicts with the approved architecture, explain the conflict and request a decision rather than silently changing the design.