# Briefloom
## Product Requirements Document (PRD)

**Product:** Briefloom — Local AI Research Assistant  
**Document status:** Final draft for approval  
**Version:** 1.0  
**Product type:** Single-user local web application

---

## 1. Product Overview

Briefloom is a local-first AI-powered research assistant designed to help users conduct structured research using documents stored on their local computers.

Users provide a research objective and authorize specific local files or folders. Briefloom processes the documents, retrieves relevant information, analyzes evidence, identifies contradictions and produces structured research findings with source citations.

Users can refine findings, request further investigation, edit research sections and generate professional research reports and editable PowerPoint presentations.

Briefloom is not intended to be a general-purpose internet research agent. It will not independently search the internet or access arbitrary external resources.

## 2. Product Objectives

1. Simplify research across large collections of local documents.
2. Improve the accuracy and traceability of research findings.
3. Provide evidence-backed conclusions with source citations.
4. Reduce repetitive document reading and information extraction.
5. Support iterative research and user-controlled refinement.
6. Generate professional research reports and presentations.
7. Maintain privacy through local document processing and controlled cloud AI access.

## 3. Target Users

Initial target: Individual professionals and researchers who work with multiple business or research documents.

Potential use cases:
- Business research and analysis.
- Internal project research.
- Market and competitor analysis using supplied documents.
- Technical research.
- Policy and document analysis.
- Preparation of executive reports and presentations.

Multi-user collaboration is outside the initial scope.

## 4. Product Scope

### 4.1 Included

- Local file and folder selection.
- Recursive folder scanning.
- PDF, DOCX, XLSX, PPTX, TXT, MD and CSV support.
- Document extraction and structure preservation.
- Local document indexing.
- Hybrid keyword and semantic retrieval.
- AI-driven research planning.
- Multi-agent research orchestration.
- Evidence-backed findings.
- Source citations and excerpts.
- Contradiction and evidence-gap detection.
- Interactive findings dashboard.
- Direct editing and AI-assisted refinement.
- Research project and session management.
- DOCX, PDF and PPTX exports.
- Presentation templates and version history.
- Local authentication.
- Progress monitoring and job management.

### 4.2 Excluded from initial release

- Independent internet research.
- SharePoint and Microsoft Graph integration.
- Google Drive, OneDrive and other cloud storage integrations.
- Multi-user collaboration and role management.
- Scanned PDF OCR.
- Image-based document understanding.
- Email and legacy Office formats.
- Browser-based PowerPoint editing.
- Automatic external actions or document modification.
- Desktop packaging and automatic application launcher.

## 5. Supported Document Formats

| Format | Extraction requirements |
|---|---|
| PDF | Text, page numbers and sections |
| DOCX | Headings, paragraphs and tables |
| XLSX | Sheets, cell ranges, headers and formula/cached values |
| PPTX | Slide numbers, titles, text and tables |
| TXT | Plain text |
| MD | Headings, paragraphs and lists |
| CSV | Rows, columns and headers |

Extraction must preserve source locations sufficiently to trace findings back to the original documents.

Unsupported, corrupted and password-protected documents must generate clear warnings rather than silently disappearing from processing.

## 6. User Workflows

### 6.1 Workspace Setup

1. User opens Briefloom.
2. User authenticates using local credentials.
3. User creates or selects a research workspace.
4. User selects authorized local folders.
5. User configures workspace confidentiality policies.
6. Briefloom scans and indexes eligible documents.
7. User reviews source availability and indexing warnings.

### 6.2 Research Execution

1. User creates a research project or independent research task.
2. User enters the research objective.
3. User selects available sources and can exclude documents.
4. User optionally enables supplementary model knowledge.
5. Briefloom plans the research task.
6. Retrieval identifies relevant document passages.
7. Analysis produces findings and supporting evidence.
8. Validation checks citations, contradictions and evidence coverage.
9. Briefloom presents the findings and remaining research gaps.

### 6.3 Findings Refinement

Users can:
- Edit findings directly.
- Request AI-assisted rewriting or refinement.
- Add notes.
- Mark findings as important.
- Exclude sources.
- Request additional investigation.
- Add, remove, rename and reorder research sections.
- Accept results with documented limitations.

User edits must not silently modify original AI-generated findings or their evidence records.

### 6.4 Report Generation

Users can generate:
- Editable DOCX reports.
- PDF reports.
- Editable PowerPoint presentations.

Research reports and PowerPoint presentations maintain separate structures.

### 6.5 Presentation Generation

1. AI proposes a presentation outline.
2. User reviews and edits the outline.
3. User selects a built-in or uploaded PPTX template.
4. User previews the proposed structure.
5. User explicitly approves generation.
6. Briefloom creates an editable PPTX.
7. User can edit externally or request AI-assisted updates.
8. Briefloom saves a new version instead of silently overwriting the previous version.

## 7. Research and Evidence Requirements

Each finding must maintain:
- Finding identifier.
- Title and description.
- Research section.
- Supporting evidence references.
- Source document and location.
- Evidence status.
- Creation and modification timestamps.
- Original AI-generated content.
- Current approved or user-edited content.

Evidence statuses:

1. Supported.
2. Partially Supported.
3. Conflicting Evidence.
4. Unverified.

Do not use numerical confidence scores as a replacement for evidence status.

A user edit must not automatically promote a finding to Supported.

## 8. Source Management

Source selection follows a hybrid model.

- AI proposes relevant sources.
- Users can include and exclude documents.
- Explicit user exclusions take precedence.
- Users can explicitly re-include previously excluded sources.
- The interface must display included and excluded documents.

Persistent workspace sources and temporary task-level sources must remain distinct.

Deleting a task must not delete a shared workspace source.

## 9. Privacy and Security Requirements

### PII

Use local hybrid detection:
- Microsoft Presidio.
- Custom regular expressions.
- Local NLP/NER.
- Organization-specific recognizers.

High-risk PII is automatically redacted. Ambiguous detections require user review.

Fail closed if detection, redaction or validation fails.

### Confidentiality

Classification levels:
- Public.
- Internal.
- Confidential.
- Restricted.

Use hybrid classification: users assign authoritative classifications, while automated analysis provides suggestions.

Unclassified documents default to Confidential.

Higher-classification suggestions require review and block cloud transmission until resolved.

### Cloud transmission

All cloud LLM requests must pass through a local Privacy & Policy Engine.

- Public: allowed after mandatory privacy checks.
- Internal: governed by workspace policy.
- Confidential: explicit authorization required.
- Restricted: blocked by default.

PII redaction never overrides confidentiality restrictions.

## 10. Research Progress and Error Handling

The application must display:
- Overall progress.
- Current processing stage.
- Completed and pending stages.
- Warnings and failures.
- Research iteration count.
- Source processing status.
- Job start and completion status.

Incomplete research should still produce the best available results, with limitations clearly identified.

Transient errors receive bounded retries. Permanent source errors are skipped with warnings. Critical privacy or evidence-integrity failures stop the affected operation.

## 11. Research Persistence

Briefloom supports:
- Persistent projects.
- Independent quick tasks.
- Research sessions.
- Saved findings and evidence.
- User edits and notes.
- Generated reports and presentations.
- Presentation version history.

Interrupted sessions are marked interrupted. The application restarts research rather than promising exact restoration of internal agent state.

Deletion is manual, explicit and confirmed by the user.

## 12. Functional Acceptance Criteria

The MVP is acceptable when:

1. Users can authenticate locally.
2. Users can select authorized files and folders.
3. Supported document types are extracted correctly.
4. Persistent documents are incrementally indexed.
5. Keyword retrieval works without Ollama.
6. Semantic retrieval works using the selected local embedding model.
7. Research tasks execute through the LangGraph supervisor.
8. Findings have traceable evidence and citations.
9. Conflicting and unsupported claims are identified.
10. Users can refine findings and request additional research.
11. Privacy checks gate every cloud LLM request.
12. User approval is required before PPTX generation.
13. DOCX, PDF and editable PPTX exports work.
14. Projects, sessions and versions persist across application restarts.
15. Users can cancel jobs and recover from supported failures.
16. Source files remain unchanged.

## 13. Non-Functional Requirements

- Local-first document processing.
- Conservative CPU and memory usage.
- No dedicated NVIDIA GPU requirement.
- Configurable cloud LLM models.
- Reproducible indexing configuration.
- Secure local authentication.
- No raw sensitive content in application logs.
- Modular and testable backend.
- Clear API contracts.
- Maintainable React frontend.
- Graceful handling of unavailable local or cloud models.

## 14. Product Success Criteria

Briefloom should demonstrate:
- Reliable source extraction.
- Relevant evidence retrieval.
- Accurate source attribution.
- Transparent limitations.
- Controlled cloud data transmission.
- Stable local execution.
- Editable and consistent research outputs.
- A manageable user workflow from research objective to final deliverable.

---

**Document status:** Final draft.