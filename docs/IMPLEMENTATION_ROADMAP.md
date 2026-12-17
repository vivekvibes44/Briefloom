# Briefloom
## Implementation Roadmap

**Version:** 1.0  
**Status:** Final draft for approval

## 1. Development Strategy

Briefloom will be developed incrementally.

Each phase must produce a working and testable result before the next phase begins.

Prioritize:
- Core functionality.
- Privacy and security.
- Evidence integrity.
- Stable data models.
- Resource-aware execution.
- Integration testing.

Avoid building all agents, interfaces and exports simultaneously.

## 2. Phase 0 — Project Foundation

### Scope

- Repository structure.
- Python environment.
- React + TypeScript + Vite setup.
- FastAPI application.
- Configuration management.
- Environment variable handling.
- Logging.
- SQLite initialization.
- Database migration framework.
- Health endpoint.
- Local startup instructions.

### Exit criteria

- Frontend and backend start locally.
- Backend health check works.
- Database initializes successfully.
- Configuration is externalized.
- No credentials are committed.

## 3. Phase 1 — Authentication and Workspace Management

### Scope

- Single-user authentication.
- Secure password hashing.
- Session expiration and logout.
- Workspace creation.
- Project creation.
- Independent task creation.
- Basic dashboard.
- Persistent metadata.

### Exit criteria

- Authentication protects application routes.
- Workspace and project records persist.
- Independent tasks work without projects.
- Unauthorized access is rejected.

## 4. Phase 2 — Local File Management

### Scope

- User-selected local folders and files.
- Path validation.
- Allowlist enforcement.
- Recursive scanning.
- File type detection.
- File-size and recursion limits.
- Excluded directory rules.
- Symlink and path traversal protection.
- Read-only source access.
- Hash-based change detection.

### Exit criteria

- Only authorized sources are accessible.
- Original files remain unchanged.
- Unsupported documents are reported.
- Folder scans handle errors safely.
- Incremental scanning detects changes.

## 5. Phase 3 — Document Extraction

### Scope

Implement extraction for:
- PDF.
- DOCX.
- XLSX.
- PPTX.
- TXT.
- MD.
- CSV.

Preserve source locations and structural information.

### Exit criteria

- Supported files extract successfully.
- Extraction artifacts persist.
- Source references remain traceable.
- Corrupt and protected files produce warnings.
- XLSX formula and cached-value behavior is validated.

## 6. Phase 4 — Privacy and Classification

### Scope

- Presidio integration.
- Custom regex recognizers.
- Local NLP/NER evaluation.
- Custom business recognizers.
- Risk-based redaction.
- Ambiguous detection review.
- Redaction validation.
- Confidentiality classification.
- User authorization.
- Privacy & Policy Engine.

### Exit criteria

- Detection and redaction occur locally.
- High-risk PII is redacted.
- Ambiguous detections can be reviewed.
- Unclassified documents default to Confidential.
- Higher-classification suggestions block transmission until reviewed.
- Critical failures fail closed.
- Cloud transmission cannot bypass policy checks.

## 7. Phase 5 — Indexing and Retrieval

### Scope

- Structure-aware chunking.
- SQLite metadata.
- FTS5 keyword indexing.
- Ollama integration.
- Nomic and MiniLM benchmarking.
- FAISS indexing.
- Hybrid retrieval.
- RRF.
- Incremental indexing.
- Cache reuse.
- Index rebuild capability.

### Exit criteria

- Keyword search works without Ollama.
- Semantic retrieval works with the selected model.
- Benchmark results are recorded.
- Model and chunking metadata persist.
- No incompatible embeddings are mixed.
- Indexing handles interrupted jobs.

## 8. Phase 6 — Background Jobs and Progress

### Scope

- SQLite-backed job registry.
- Controlled local workers.
- Progress snapshots.
- Retry policy.
- Cancellation.
- Duplicate-job prevention.
- Restart recovery.
- SSE progress streaming.
- React progress timeline.

### Exit criteria

- Jobs persist across restarts.
- Duplicate jobs are prevented.
- Cancellation is cooperative.
- Retry limits are enforced.
- SSE reconnects successfully.
- UI displays warnings and failures.

## 9. Phase 7 — LLM Integration

### Scope

- Provider-independent LLM interface.
- Groq adapter.
- Configuration-based model selection.
- One-model and two-model benchmark.
- Structured output handling.
- Rate-limit handling.
- Token and latency tracking.
- Prompt templates.
- Request validation.

### Exit criteria

- LLM requests pass through the Privacy & Policy Engine.
- Model IDs are configurable.
- Benchmark results are documented.
- Structured outputs are validated.
- Tool-use and structured-output orchestration respects provider limitations.
- Failures do not corrupt research state.

## 10. Phase 8 — LangGraph Research Workflow

### Scope

- Research Supervisor.
- Planning Agent.
- Retrieval Agent.
- Analysis Agent.
- Validation Agent.
- Shared state schemas.
- Controlled agent updates.
- Maximum three iterations.
- Completion criteria.
- Research warnings and limitations.

### Exit criteria

- Research objectives become structured questions.
- Retrieval uses authorized sources only.
- Findings include evidence references.
- Conflicting evidence is preserved.
- Unsupported claims are identified.
- Iteration limits are enforced.
- Incomplete research is reported honestly.

## 11. Phase 9 — Research Interface and Refinement

### Scope

- Research dashboard.
- Findings cards.
- Structured report preview.
- Source excerpts.
- Evidence status.
- Source inclusion and exclusion.
- Section editor.
- Notes and important markers.
- Direct findings editing.
- AI-assisted refinement.
- Further-investigation requests.

### Exit criteria

- Findings and evidence remain synchronized.
- User edits are preserved.
- Original AI findings remain available.
- Evidence cannot be silently changed.
- User exclusions are respected.

## 12. Phase 10 — DOCX and PDF Reports

### Scope

- Structured report data model.
- DOCX generation with python-docx.
- PDF generation with ReportLab.
- Sections and headings.
- Tables.
- References.
- Page numbering.
- Headers and footers.
- Output version records.

### Exit criteria

- Both formats contain consistent research content.
- Citations remain traceable.
- Output files open correctly.
- Generated files are saved and downloadable.

## 13. Phase 11 — PowerPoint Generation

### Scope

- Presentation outline generation.
- Separate slide outline model.
- Built-in templates.
- User-uploaded PPTX templates.
- Template compatibility inspection.
- Layout mapping.
- Preview.
- Explicit user approval.
- Editable PPTX generation.
- External editing workflow.
- AI-assisted updates.
- Named version checkpoints.

### Exit criteria

- PPTX is editable.
- Generation requires explicit approval.
- User templates are handled according to supported layouts.
- Versions do not silently overwrite each other.
- Restoring an earlier version works.

## 14. Phase 12 — Integration and Hardening

### Scope

- End-to-end testing.
- Security testing.
- Privacy testing.
- Failure injection.
- Resource profiling.
- Data consistency tests.
- Index recovery.
- Export validation.
- UI improvements.
- Documentation updates.

### Exit criteria

- Complete research workflow works.
- Source files remain unchanged.
- Privacy failures block transmission.
- Interrupted jobs recover safely.
- Findings retain correct evidence links.
- Reports and presentations generate successfully.
- Resource consumption is measured and acceptable.

## 15. Testing Strategy

### Unit tests

- Path authorization.
- Extraction.
- Chunking.
- PII detection.
- Redaction.
- Classification.
- Indexing.
- Retrieval.
- Evidence validation.
- Export generation.

### Integration tests

- File selection to indexing.
- Privacy gate to LLM.
- LangGraph workflow.
- Job manager to SSE.
- Findings to reports.
- Findings to PPTX.

### Security tests

- Path traversal.
- Symlink escape.
- Unauthorized source access.
- Prompt injection in documents.
- PII leakage.
- Confidentiality policy bypass.
- Session security.
- Unsafe deletion.

### Performance tests

- Batch indexing.
- RAM consumption.
- Query latency.
- Large folder scanning.
- Concurrent job behavior.
- Application restart recovery.

## 16. Development Rules

- Implement in phase order unless dependencies justify a change.
- Write tests for critical functionality before integration.
- Do not add unnecessary infrastructure.
- Keep business logic separate from AI orchestration.
- Use typed interfaces and validated schemas.
- Avoid hard-coded model identifiers.
- Do not bypass privacy controls for testing.
- Document architectural changes.
- Do not silently change finalized requirements.

## 17. Final Completion Criteria

Briefloom is ready for demonstration when a user can:

1. Log in.
2. Create a workspace and project.
3. Select local documents.
4. Process and index those documents.
5. Start a research task.
6. Review evidence-backed findings.
7. Identify contradictions and research gaps.
8. Refine findings.
9. Generate DOCX and PDF reports.
10. Approve and generate an editable PPTX.
11. Revisit saved projects and versions.
12. Delete data explicitly and safely.

---

**Document status:** Final draft.