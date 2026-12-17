# Briefloom
## Database and Storage Design

**Version:** 1.0  
**Status:** Final draft for approval

## 1. Storage Principles

Briefloom uses a hierarchical hybrid storage architecture.

- SQLite is the source of truth for application metadata and relationships.
- The local filesystem stores extracted content, working artifacts and generated outputs.
- FAISS stores semantic vector indexes.
- SQLite FTS5 provides keyword retrieval.
- Indexes are rebuildable.
- Original source documents remain read-only.

## 2. Logical Data Hierarchy

Workspace  
→ Project  
→ Research Task / Session  
→ Research Questions  
→ Findings  
→ Claims and Evidence  
→ Reports and Presentations

Sources may be attached to workspaces, projects or independent tasks.

Independent tasks must be supported without requiring a project.

Project tasks inherit authorized project sources but maintain their own temporary sources and exclusions.

## 3. Core Entities

### Workspace

Represents a user's persistent research environment.

Attributes:
- workspace_id.
- name.
- description.
- configuration.
- privacy policy.
- classification policy.
- created_at.
- updated_at.

### Project

Represents a persistent research initiative.

Attributes:
- project_id.
- workspace_id.
- name.
- description.
- research objective.
- status.
- created_at.
- updated_at.

### Research Task / Session

Represents an independent or project-associated research execution.

Attributes:
- task_id.
- workspace_id.
- project_id, nullable.
- objective.
- status.
- supplementary knowledge setting.
- iteration count.
- completion summary.
- created_at.
- updated_at.

### Source

Represents an authorized original document or source path.

Attributes:
- source_id.
- workspace_id.
- project_id, nullable.
- original_path.
- filename.
- file_format.
- file_size.
- content_hash.
- classification.
- source_type.
- access_status.
- created_at.
- updated_at.

### Document Version

Represents a particular version of a source document.

Attributes:
- document_version_id.
- source_id.
- content_hash.
- extraction_status.
- extraction_artifact_path.
- parser_version.
- created_at.

### Chunk

Represents an indexed document passage.

Attributes:
- chunk_id.
- document_version_id.
- chunk_index.
- content_artifact_path.
- source_location.
- content_hash.
- token_count.
- embedding_model.
- embedding_dimensions.
- indexing_status.

### Research Question

Attributes:
- question_id.
- task_id.
- question_text.
- priority.
- status.
- created_at.

### Finding

Attributes:
- finding_id.
- task_id.
- question_id, nullable.
- section_id.
- title.
- original_ai_content.
- current_content.
- evidence_status.
- user_edited.
- created_at.
- updated_at.

### Evidence

Attributes:
- evidence_id.
- task_id.
- chunk_id.
- source_id.
- document_version_id.
- excerpt_artifact_path.
- source_location.
- evidence_type.
- validation_status.
- created_at.

### Claim-Evidence Relationship

Attributes:
- relationship_id.
- finding_id.
- evidence_id.
- relationship_type.
- supporting_note.

This allows findings to reference multiple evidence records and evidence to support multiple findings.

### Research Section

Attributes:
- section_id.
- task_id.
- title.
- description.
- display_order.
- created_at.
- updated_at.

### Iteration

Attributes:
- iteration_id.
- task_id.
- iteration_number.
- status.
- summary.
- started_at.
- completed_at.

### Job

Attributes:
- job_id.
- workspace_id.
- task_id, nullable.
- job_type.
- status.
- progress.
- retry_count.
- idempotency_key.
- error_summary.
- created_at.
- started_at.
- completed_at.

### Report

Attributes:
- report_id.
- task_id.
- report_type.
- output_format.
- output_path.
- status.
- created_at.

### Presentation

Attributes:
- presentation_id.
- task_id.
- title.
- selected_template_id.
- status.
- created_at.

### Presentation Version

Attributes:
- presentation_version_id.
- presentation_id.
- version_number.
- checkpoint_name.
- output_path.
- approved_findings_snapshot.
- template_version.
- created_at.

### Template

Attributes:
- template_id.
- workspace_id.
- template_name.
- template_path.
- template_type.
- compatibility_metadata.
- created_at.

### Classification Review

Attributes:
- review_id.
- source_id.
- existing_classification.
- suggested_classification.
- review_status.
- reviewer_decision.
- created_at.
- reviewed_at.

### Audit Record

Attributes:
- audit_id.
- actor_type.
- action.
- resource_type.
- resource_id.
- outcome.
- timestamp.
- sanitized_metadata.

Never store raw document contents, PII values or sensitive prompts in audit metadata.

## 4. Relationship Rules

- A workspace can contain multiple projects.
- A workspace can contain independent research tasks.
- A project can contain multiple tasks.
- A task can reference multiple sources.
- A source can have multiple versions.
- A document version can contain multiple chunks.
- A task can contain multiple questions, findings and iterations.
- Findings can have multiple evidence relationships.
- Evidence references specific document versions and chunks.
- A task can generate multiple reports.
- A presentation can contain multiple versions.
- Jobs may be associated with a task or workspace.

Use foreign keys and database constraints wherever applicable.

## 5. Source Authorization Model

Maintain explicit relationships between tasks and sources.

Suggested logical association:

TaskSource:
- task_id.
- source_id.
- inclusion_status.
- source_origin.
- exclusion_reason.
- created_at.

Possible inclusion statuses:
- Included.
- Excluded.
- Proposed.
- Pending review.

User exclusions take precedence over AI source-selection suggestions.

Temporary task sources must be identifiable separately from shared workspace sources.

## 6. Filesystem Structure

Suggested managed storage layout:

```text
briefloom_data/
    database/
        briefloom.db

    workspaces/
        {workspace_id}/
            extracted/
            redacted/
            chunks/
            indexes/
                faiss/
            projects/
                {project_id}/
                    reports/
                    presentations/
                    templates/
            tasks/
                {task_id}/
                    temporary_sources/
                    processing/
                    outputs/

    cache/
    logs/
```

Original source files should not be copied into managed storage unless explicitly required for temporary processing.

Temporary copies must be cleaned up according to lifecycle rules.

## 7. Index Architecture

### FTS5

Stores searchable text and associated identifiers.

Required metadata:
- chunk_id.
- document_version_id.
- source_id.
- searchable content.
- relevant metadata.

### FAISS

Stores embeddings and vector-to-chunk mappings.

Use a stable mapping between FAISS identifiers and SQLite chunk identifiers.

SQLite remains authoritative.

### Rebuildability

FAISS and FTS5 must be reconstructible from persisted content artifacts and database metadata.

### Model changes

Store:
- Model name.
- Model digest.
- Embedding dimensions.
- Chunking version.
- Chunk content hash.
- Index creation timestamp.

Do not mix incompatible embedding dimensions or model versions in one index.

## 8. Versioning and Change Detection

Use file hashes to detect content changes.

When a document changes:
1. Identify the updated source.
2. Create a new document version.
3. Re-extract the content.
4. Re-run privacy and classification processing.
5. Recreate affected chunks.
6. Recompute embeddings.
7. Update search indexes.
8. Preserve the previous version according to retention rules.

Do not silently associate old evidence with a new document version.

## 9. Deletion and Retention

Manual deletion only.

Deleting a task removes its:
- Findings.
- Evidence associations.
- Iterations.
- Task reports.
- Task presentations.
- Temporary source content.
- Task-specific cache and artifacts.

Deleting a project must not unintentionally delete shared workspace sources.

Deleting a workspace requires explicit confirmation and coordinated cleanup of associated resources.

Maintain referential integrity and prevent orphaned index entries.

## 10. Transaction and Consistency Rules

- Use SQLite transactions for related metadata updates.
- Use stable identifiers across the database and filesystem.
- Write artifacts safely before committing references to them.
- Track indexing operations so interrupted jobs can be reconciled.
- Avoid relying on FAISS or FTS5 as the authoritative record.
- Use migration scripts for database schema changes.
- Back up critical metadata before destructive migrations.

## 11. Schema Implementation Notes

This document defines the logical model, not the final SQL migration.

During implementation:
- Select appropriate UUID or stable identifier formats.
- Define indexes for frequently queried foreign keys and statuses.
- Define unique constraints for idempotency keys and version numbers.
- Use explicit enum or constrained status values.
- Define cascade behavior carefully.
- Implement database migrations.
- Test deletion and recovery behavior.

---

**Document status:** Final draft.