# Briefloom
## Technical Architecture Document (TAD)

**Version:** 1.0  
**Status:** Final draft for approval

## 1. Architecture Overview

Briefloom uses a modular monolithic architecture.

The application runs locally and exposes a React frontend through a FastAPI backend. Research orchestration is handled by LangGraph. Local document processing and indexing are separated from cloud LLM reasoning.

The application is not divided into microservices.

### Architectural principles

1. Local-first document processing.
2. Explicit source authorization.
3. Privacy before cloud transmission.
4. Evidence-backed research.
5. Controlled agent communication.
6. Persistent and recoverable application state.
7. Modular business logic.
8. Bounded resource consumption.
9. No silent changes to user-approved outputs.

## 2. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Language | TypeScript |
| Frontend tooling | Vite |
| Backend | Python |
| API framework | FastAPI |
| Orchestration | LangGraph |
| Cloud LLM | Groq |
| Embeddings | Ollama |
| Vector search | FAISS |
| Keyword search | SQLite FTS5 |
| Metadata database | SQLite |
| File storage | Managed local filesystem |
| PDF extraction | PyMuPDF or suitable parser |
| DOCX extraction | python-docx |
| XLSX extraction | openpyxl |
| PPTX extraction | python-pptx |
| PDF generation | ReportLab |
| DOCX generation | python-docx |
| PPTX generation | python-pptx |
| Progress updates | Server-Sent Events |
| Background jobs | SQLite-backed local job manager |

Exact dependency versions must be pinned and verified during implementation.

## 3. High-Level Architecture

### Frontend

Responsibilities:
- Authentication interface.
- Workspace and project management.
- Local source selection through backend-authorized paths.
- Research task configuration.
- Research dashboard.
- Findings and evidence preview.
- Source review and exclusions.
- Presentation outline editor.
- Template selection.
- Export management.
- Progress timeline.

### Backend

Responsibilities:
- Authentication and session management.
- API endpoints.
- Workspace and project management.
- File authorization.
- Document processing.
- Privacy and policy enforcement.
- Research orchestration.
- Job scheduling.
- Progress event publishing.
- Report and presentation generation.
- Persistent state management.

### Application Services

Logical services:

1. Authentication Service.
2. Workspace Service.
3. Local File Manager.
4. Document Extraction Service.
5. Document Classification Service.
6. PII Detection and Redaction Service.
7. Privacy & Policy Engine.
8. Embedding Service.
9. Indexing Service.
10. Retrieval Service.
11. Research Orchestration Service.
12. Evidence Validation Service.
13. Job Manager.
14. Report Generation Service.
15. Presentation Generation Service.
16. Version Management Service.

## 4. Research Agent Architecture

Use a LangGraph supervisor pattern with five logical agents.

### Research Supervisor

- Owns the research workflow.
- Maintains authoritative shared state.
- Controls iteration limits.
- Assigns work.
- Validates and merges agent outputs.
- Determines completion.

### Planning Agent

- Breaks down the research objective.
- Produces research questions.
- Identifies expected evidence.
- Proposes research sections.

### Retrieval Agent

- Searches authorized and eligible documents.
- Uses keyword and semantic retrieval.
- Returns relevant passages with source locations.
- Cannot change the research objective or approve findings.

### Analysis Agent

- Synthesizes retrieved evidence.
- Produces findings and claims.
- Identifies relationships and contradictions.
- Must associate factual claims with evidence references.

### Validation Agent

- Checks citation integrity.
- Evaluates evidence support.
- Identifies unsupported claims.
- Detects conflicts and research gaps.
- Returns structured validation results.

### Orchestration rules

- Maximum three research iterations.
- Automatic completion when defined criteria are met.
- Bounded document and chunk retrieval.
- Token and execution budgets.
- Structured agent inputs and outputs.
- Schema validation before shared-state updates.
- Supervisor-controlled state merging.

Agents receive only the information required for their assigned responsibilities.

Do not expose internal chain-of-thought.

## 5. Shared State Design

Use a hybrid shared-state approach.

The supervisor owns the canonical research state.

Agents receive controlled input objects and return structured outputs.

Representative state groups:

- Research objective.
- Workspace and project identifiers.
- Authorized source identifiers.
- Excluded source identifiers.
- Research questions.
- Current iteration.
- Retrieved evidence references.
- Proposed findings.
- Validated findings.
- Research sections.
- User edits.
- Warnings and limitations.
- Completion status.

Agent outputs must not directly modify unrelated state.

## 6. Document Processing Pipeline

1. Receive user-authorized local file or folder.
2. Validate path and access permissions.
3. Scan eligible documents.
4. Detect file changes using hashes and metadata.
5. Extract document structure.
6. Store extraction artifacts locally.
7. Perform local PII detection.
8. Apply redaction and validation.
9. Perform confidentiality classification checks.
10. Generate embeddings for eligible content.
11. Update FAISS and FTS5 indexes.
12. Record processing status.

Persistent workspace documents are indexed in the background.

Temporary task-level documents are processed on demand.

Unchanged documents reuse cached extraction and embeddings.

## 7. Retrieval Architecture

Use hybrid retrieval combining:

- SQLite FTS5 keyword search.
- FAISS semantic similarity search.
- Metadata filters.
- Source and document context.

Combine rankings using Reciprocal Rank Fusion (RRF).

Optional reranking can be evaluated later.

Retrieval results must preserve:
- Document identifier.
- Document version.
- Chunk identifier.
- Source location.
- Relevant excerpt.
- Retrieval metadata.

Similarity is not proof of factual correctness.

## 8. Embedding Strategy

Use Ollama locally.

Benchmark:
- `nomic-embed-text`.
- `all-minilm`.

Evaluate:
- Recall@5 and Recall@10.
- MRR and nDCG.
- Citation support.
- Indexing time.
- Query latency.
- RAM consumption.
- Index size.

The selected model must be used consistently for query and document embeddings.

Store model identifier, digest, dimensions and chunking configuration.

Never mix embedding models in the same FAISS index.

If Ollama is unavailable, keyword search remains operational with a warning.

## 9. Privacy and Classification Architecture

### PII detection

Use Presidio, custom regex, local NLP/NER and custom recognizers.

Detection and redaction run locally.

High-risk detections are automatically redacted. Ambiguous detections require review.

### Confidentiality classification

Classification levels:
- Public.
- Internal.
- Confidential.
- Restricted.

Users assign authoritative classifications.

Automated classification only suggests changes.

Unclassified documents default to Confidential.

A higher-classification suggestion blocks cloud transmission until reviewed.

### Privacy & Policy Engine

Every cloud LLM request must pass through this service.

Required checks:
1. Source authorization.
2. Classification eligibility.
3. User authorization where required.
4. PII detection completion.
5. Redaction completion.
6. Sanitization validation.
7. Request payload validation.

Any critical failure results in a blocked transmission.

### Document security

Treat all document content as untrusted input.

- Separate system instructions from document content.
- Do not execute document instructions.
- Use structured evidence objects.
- Restrict agent tools.
- Validate agent output.
- Use prompt-injection detection as an additional safeguard, not the primary security boundary.
- Never allow document text to change authorization or privacy policy.

## 10. Cloud LLM Architecture

Use a provider-independent LLM interface with a Groq adapter.

Model IDs are configurable.

Benchmark:
- One-model configuration.
- Two-model configuration.

Evaluate planning, synthesis, citations, conflict detection, structured output reliability, tool use, latency, tokens, costs and rate limits.

Important Groq integration constraint: structured outputs and tool use may not be supported together in the same request for the selected models. Design separate orchestration stages where required.

Exact model selection is deferred until benchmark completion.

## 11. Background Execution

Use a SQLite-backed local job manager.

Job types:
- Scanning.
- Extraction.
- PII detection and redaction.
- Embedding generation.
- Index updates.
- Research.
- Export generation.

Initial execution policy:
- One CPU-heavy job at a time.
- One active research job.
- Controlled lightweight tasks.
- Cooperative cancellation.
- Three attempts for retryable transient errors.
- Exponential backoff.
- Idempotency keys.
- Duplicate-job prevention.
- Safe restart recovery.

No Redis or Celery in the initial implementation.

## 12. Progress Communication

Use SSE for server-to-client progress.

Use REST endpoints for:
- Start.
- Cancel.
- Approve.
- Reject.
- Refine.
- Other user commands.

Persist job state and progress snapshots in SQLite.

SSE events may include:
- job_started.
- stage_updated.
- source_processed.
- warning.
- job_completed.
- job_failed.

Do not expose sensitive document content or internal reasoning in progress messages.

## 13. Storage Architecture

Use a hierarchical hybrid storage model.

### SQLite

Stores:
- Workspaces.
- Projects.
- Tasks and sessions.
- Source metadata.
- Document versions.
- Chunk metadata.
- Research questions.
- Findings.
- Evidence relationships.
- Iterations.
- Jobs.
- Reports.
- Presentation versions.
- Audit records.

### Managed filesystem

Stores:
- Extracted text.
- Redacted working copies.
- Chunk artifacts.
- Generated reports.
- Generated presentations.
- Temporary processing files.

### FAISS

Stores vector indexes and vector mappings.

### FTS5

Stores searchable text and metadata needed for keyword retrieval.

SQLite is the authoritative source for document and chunk identity.

FAISS and FTS5 must be rebuildable from persisted source artifacts and metadata.

## 14. Export Architecture

### DOCX

Use python-docx.

### PDF

Use ReportLab directly.

### PPTX

Use python-pptx.

All outputs must derive from structured research data.

Report structure and presentation slide structure remain separate.

PPTX generation requires explicit user approval.

Built-in and user-uploaded templates are supported, subject to compatible layout mapping.

## 15. Authentication and Deployment

Initial deployment:
- Single-user local password authentication.
- Secure password hashing.
- Session expiration.
- Logout.
- Protected projects and files.
- Manual application startup.
- Localhost browser access.

No multi-user roles initially.

## 16. Error Handling

Transient errors receive bounded retries.

Permanent document errors are skipped with warnings.

Critical privacy, authorization and evidence-integrity failures stop the affected operation.

Interrupted research sessions are marked interrupted and can be restarted.

## 17. Architectural Quality Attributes

- Modularity.
- Testability.
- Local resource efficiency.
- Source traceability.
- Reproducible indexing.
- Privacy enforcement.
- Graceful degradation.
- Persistent state.
- Recoverability.
- Explicit user approvals.

---

**Document status:** Final draft.