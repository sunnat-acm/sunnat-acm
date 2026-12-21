# Original Claude Skills and AI Projects: 200-Repository Roadmap

This roadmap is informed by current GitHub interest in Claude Code skills,
agent workflows, codebase knowledge, evaluation, and developer productivity.
It is a project-idea registry, not a plan to copy or repackage other projects.
Every repository will have original instructions and implementation, its own
tests, README, MIT license, and CI. No project is complete until published and
verified. Work proceeds in 40 batches of five.

## Claude-compatible skills (100)

### Batch 1 - First local batch

| Repository | Original purpose | Status |
|---|---|---|
| claude-skill-api-contract-reviewer | Review OpenAPI JSON completeness with a local deterministic auditor. | Implemented locally; tests passing |
| claude-skill-go-test-planner | Inventory Go source/test files and propose behavior-focused test coverage. | Implemented locally; tests passing |
| claude-skill-readme-auditor | Check onboarding headings and broken local README links. | Implemented locally; tests passing |
| claude-skill-incident-runbook-builder | Render a structured runbook from validated service metadata. | Implemented locally; tests passing |
| claude-skill-dependency-change-reviewer | Find common manifests and produce a human-led dependency review checklist. | Implemented locally; tests passing |

### Batch 2 - Test design

| Repository | Original purpose |
|---|---|
| claude-skill-test-fixture-designer | Propose minimal fixtures and edge cases from a described behavior. |
| claude-skill-flaky-test-triager | Classify flaky-test evidence and build a reproducible investigation plan. |
| claude-skill-coverage-gap-planner | Map changed behavior to missing tests without optimizing for raw coverage. |
| claude-skill-contract-test-planner | Plan consumer/provider contract tests from API boundaries. |
| claude-skill-test-data-minimizer | Reduce a failing test dataset while preserving the failure condition. |

### Batch 3 - Documentation and releases

| Repository | Original purpose |
|---|---|
| claude-skill-changelog-curator | Turn reviewed commit history into concise, audience-appropriate release notes. |
| claude-skill-migration-guide-writer | Draft upgrade guides from explicit before/after behavior and migration data. |
| claude-skill-docs-drift-finder | Compare docs examples with source and identify likely drift. |
| claude-skill-env-config-documenter | Build a safe configuration reference from declared variables and defaults. |
| claude-skill-architecture-decision-recorder | Produce concise ADR drafts from a decision and its alternatives. |

### Batch 4 - Go service engineering

| Repository | Original purpose |
|---|---|
| claude-skill-go-http-handler-reviewer | Review HTTP handlers for validation, status codes, and response consistency. |
| claude-skill-go-context-lifecycle | Trace Go context cancellation and timeout propagation across call paths. |
| claude-skill-go-shutdown-planner | Plan graceful shutdown behavior for servers and background workers. |
| claude-skill-go-config-reviewer | Check configuration parsing, precedence, validation, and safe defaults. |
| claude-skill-go-observability-reviewer | Review service logs, metrics, and trace propagation for operational usefulness. |

### Batch 5 - Python engineering

| Repository | Original purpose |
|---|---|
| claude-skill-python-async-reviewer | Review asyncio code for cancellation, blocking calls, and task cleanup. |
| claude-skill-python-packaging-reviewer | Check package metadata, build backend, and installable artifact assumptions. |
| claude-skill-python-typing-planner | Prioritize useful type annotations and strictness improvements. |
| claude-skill-fastapi-route-reviewer | Review FastAPI request/response validation and dependency boundaries. |
| claude-skill-pytest-fixture-architect | Design scoped pytest fixtures with explicit setup and teardown. |

### Batch 6 - PHP engineering

| Repository | Original purpose |
|---|---|
| claude-skill-laravel-validation-reviewer | Review Laravel validation rules and user-facing error behavior. |
| claude-skill-symfony-service-boundaries | Assess Symfony service responsibilities and dependency injection boundaries. |
| claude-skill-phpstan-triage | Group PHPStan findings into safe, incremental remediation steps. |
| claude-skill-composer-upgrade-planner | Plan Composer updates against PHP constraints and project tests. |
| claude-skill-psr-consistency-reviewer | Review PHP code for relevant PSR conventions and maintainability. |

### Batch 7 - JavaScript and TypeScript

| Repository | Original purpose |
|---|---|
| claude-skill-express-middleware-reviewer | Review Express middleware ordering, error flow, and request boundaries. |
| claude-skill-node-async-error-reviewer | Trace promise rejection and asynchronous error handling paths. |
| claude-skill-npm-release-checker | Prepare a package publication checklist from package metadata and scripts. |
| claude-skill-typescript-api-reviewer | Review public TypeScript API ergonomics and compatibility. |
| claude-skill-browser-state-reviewer | Inspect client state lifecycle and identify stale or duplicated state. |

### Batch 8 - Database changes

| Repository | Original purpose |
|---|---|
| claude-skill-schema-change-reviewer | Review schema changes for rollout order and backward compatibility. |
| claude-skill-index-evidence-planner | Build an evidence-based index review plan from query and schema context. |
| claude-skill-transaction-boundary-reviewer | Trace transaction boundaries and partial-failure behavior. |
| claude-skill-sql-portability-reviewer | Identify likely SQL dialect assumptions before database migration. |
| claude-skill-orm-query-reviewer | Review ORM query shape, eager loading, and persistence boundaries. |

### Batch 9 - CI and build quality

| Repository | Original purpose |
|---|---|
| claude-skill-github-actions-reviewer | Review workflow triggers, permissions, caching, and job dependencies. |
| claude-skill-release-reproducibility | Check whether documented builds can be reproduced from clean inputs. |
| claude-skill-container-build-reviewer | Review container build layering, runtime user, and image contents. |
| claude-skill-ci-failure-explainer | Summarize CI logs into evidence-linked failure hypotheses and next checks. |
| claude-skill-build-cache-reviewer | Review build cache keys for correctness and invalidation behavior. |

### Batch 10 - Infrastructure configuration

| Repository | Original purpose |
|---|---|
| claude-skill-terraform-change-reviewer | Summarize a Terraform plan and call out replacement or drift implications. |
| claude-skill-kubernetes-manifest-reviewer | Review workload probes, resource requests, and rollout configuration. |
| claude-skill-helm-values-auditor | Compare Helm values and templates for undocumented configuration. |
| claude-skill-deployment-rollback-planner | Define verifiable rollback triggers and recovery checkpoints. |
| claude-skill-environment-parity-reviewer | Compare declared development, staging, and production differences. |

### Batch 11 - On-call and reliability

| Repository | Original purpose |
|---|---|
| claude-skill-slo-definition-coach | Draft measurable service objectives from user impact and service signals. |
| claude-skill-alert-noise-reviewer | Group alert rules by actionability and duplicate notification risk. |
| claude-skill-incident-timeline-builder | Build an evidence-based incident timeline from supplied events. |
| claude-skill-postmortem-facilitator | Guide blameless analysis and separate facts, contributing factors, and actions. |
| claude-skill-service-dependency-mapper | Derive a dependency map from repository configuration and explicit evidence. |

### Batch 12 - Accessibility and product quality

| Repository | Original purpose |
|---|---|
| claude-skill-accessibility-test-planner | Turn UI flows into keyboard, screen-reader, and contrast test cases. |
| claude-skill-locale-completeness-reviewer | Compare locale catalogs and identify fallback or formatting gaps. |
| claude-skill-privacy-notice-reviewer | Check whether data collection descriptions match supplied system behavior. |
| claude-skill-onboarding-flow-reviewer | Find missing steps and unclear terminology in onboarding flows. |
| claude-skill-design-token-consistency | Identify inconsistent design-token use across supplied components. |

### Batch 13 - AI workflow quality

| Repository | Original purpose |
|---|---|
| claude-skill-prompt-eval-designer | Design a balanced prompt regression dataset with explicit expected outcomes. |
| claude-skill-agent-permission-reviewer | Map agent tools to least-privilege needs and human approval points. |
| claude-skill-retrieval-citation-reviewer | Check evidence traceability and citation coverage in generated answers. |
| claude-skill-structured-output-reviewer | Review schemas, validation, and recovery paths for model-generated data. |
| claude-skill-model-fallback-planner | Plan transparent fallback behavior for unavailable or unsuitable models. |

### Batch 14 - Cloud operations and cost

| Repository | Original purpose |
|---|---|
| claude-skill-cloud-billing-diff | Explain changes between normalized cloud billing exports. |
| claude-skill-quota-capacity-planner | Compare declared capacity with observed usage and growth assumptions. |
| claude-skill-object-lifecycle-reviewer | Review object retention and archival policies against stated requirements. |
| claude-skill-cloud-access-reviewer | Inspect declared cloud roles for unnecessary permissions at a policy level. |
| claude-skill-backup-restore-drill | Draft a testable backup restore exercise with recovery evidence. |

### Batch 15 - Defensive software hygiene

| Repository | Original purpose |
|---|---|
| claude-skill-secret-free-commit-reviewer | Find accidental credential-like strings in a proposed diff without exposing values. |
| claude-skill-dependency-license-reviewer | Summarize dependency license changes for human approval. |
| claude-skill-auth-flow-reviewer | Review application authentication flows for documented trust boundaries. |
| claude-skill-input-validation-planner | Map untrusted inputs to validation and error-handling test cases. |
| claude-skill-data-retention-reviewer | Compare storage behavior against an explicitly supplied retention policy. |

### Batch 16 - Additional language workflows

| Repository | Original purpose |
|---|---|
| claude-skill-rust-error-design | Review Rust error types and caller-facing recovery semantics. |
| claude-skill-java-service-reviewer | Review Java service boundaries, nullability, and resource lifecycle. |
| claude-skill-cpp-resource-lifecycle | Trace ownership and resource cleanup from supplied C++ code. |
| claude-skill-csharp-async-reviewer | Review C# async usage, cancellation tokens, and disposal. |
| claude-skill-kotlin-coroutine-reviewer | Review coroutine scopes, cancellation, and dispatcher selection. |

### Batch 17 - Technical writing

| Repository | Original purpose |
|---|---|
| claude-skill-runbook-quality-checker | Check operational docs for prerequisites, verification, and escalation. |
| claude-skill-api-example-verifier | Compare API examples with schemas and test fixtures. |
| claude-skill-technical-glossary-builder | Extract domain terms and create a reviewed glossary draft. |
| claude-skill-architecture-map-writer | Produce a code-linked architecture overview from repository evidence. |
| claude-skill-contributor-guide-reviewer | Check contribution docs for setup, tests, and review expectations. |

### Batch 18 - Analytics and data engineering

| Repository | Original purpose |
|---|---|
| claude-skill-etl-test-planner | Plan transformation tests around source, null, and retry behavior. |
| claude-skill-data-contract-reviewer | Review dataset schemas, ownership, and compatibility expectations. |
| claude-skill-metric-definition-reviewer | Check metric definitions for denominator, window, and aggregation clarity. |
| claude-skill-data-lineage-documenter | Trace source-to-output transformations using explicit code references. |
| claude-skill-csv-edge-case-reviewer | Plan tests for encoding, quoting, delimiters, and malformed rows. |

### Batch 19 - GitHub collaboration

| Repository | Original purpose |
|---|---|
| claude-skill-issue-reproduction-coach | Convert a bug report into a minimal, non-destructive reproduction plan. |
| claude-skill-pr-template-reviewer | Check pull request descriptions for scope, tests, risks, and screenshots. |
| claude-skill-label-taxonomy-planner | Propose a small, consistent issue-label taxonomy from team workflows. |
| claude-skill-release-candidate-reviewer | Check release evidence, migration notes, and readiness criteria. |
| claude-skill-contribution-path-reviewer | Find barriers for first-time contributors in the repository workflow. |

### Batch 20 - Developer workflow skills

| Repository | Original purpose |
|---|---|
| claude-skill-task-breakdown-coach | Decompose a feature into independently verifiable implementation tasks. |
| claude-skill-safe-refactor-planner | Plan behavior-preserving refactors with checkpoints and regression tests. |
| claude-skill-commit-message-coach | Suggest concise commit messages grounded in the actual staged diff. |
| claude-skill-codebase-search-guide | Create targeted search plans for unfamiliar repositories and symbols. |
| claude-skill-review-feedback-resolver | Turn review comments into explicit code changes and validation steps. |

## AI applications and developer tools (100)

### Batch 21 - Evaluation and benchmarks

| Repository | Original purpose |
|---|---|
| ai-prompt-regression-lab | Run versioned prompt cases and compare structured outputs across adapters. |
| ai-model-quality-card | Generate reproducible model evaluation cards from local benchmark results. |
| ai-judge-calibration-kit | Measure agreement between human ratings and model-based evaluators. |
| ai-rag-retrieval-benchmark | Compare retrieval strategies against a labeled local query set. |
| ai-output-schema-bench | Benchmark schema adherence and repair rates using provider adapters. |

### Batch 22 - Local knowledge and retrieval

| Repository | Original purpose |
|---|---|
| ai-local-doc-indexer | Index a local document folder with source-aware retrieval and deletion. |
| ai-citation-coverage-checker | Measure whether generated claims cite retrieved source passages. |
| ai-chunking-comparison-lab | Compare text chunking strategies against a supplied question set. |
| ai-knowledge-base-diff | Report changed and removed source passages between index versions. |
| ai-private-search-workbench | Search local notes with pluggable embedding and keyword adapters. |

### Batch 23 - AI data preparation

| Repository | Original purpose |
|---|---|
| ai-dataset-deduplicator | Detect exact and near-duplicate training/evaluation records locally. |
| ai-data-labeling-queue | Manage human review tasks and export versioned annotations. |
| ai-synthetic-data-auditor | Check synthetic datasets for schema, diversity, and leakage indicators. |
| ai-pii-redaction-workbench | Preview and redact configurable personal-data patterns before model use. |
| ai-eval-case-generator | Draft evaluation cases from a schema with human approval and provenance. |

### Batch 24 - Model routing and usage

| Repository | Original purpose |
|---|---|
| ai-provider-adapter-kit | Define a small provider-neutral interface with mockable test adapters. |
| ai-token-budget-planner | Estimate token budgets from local text and configurable tokenizer adapters. |
| ai-request-cost-ledger | Record provider usage metadata and summarize project-level costs. |
| ai-model-fallback-lab | Simulate model timeout and fallback policies with deterministic fixtures. |
| ai-batch-inference-runner | Run resumable inference jobs with bounded concurrency and checkpointing. |

### Batch 25 - Agent workflow orchestration

| Repository | Original purpose |
|---|---|
| ai-human-approval-queue | Route proposed agent actions through an auditable human approval inbox. |
| ai-workflow-state-machine | Execute typed AI workflow steps with explicit state and retry rules. |
| ai-tool-contract-tester | Test agent tool schemas against valid, invalid, and boundary inputs. |
| ai-agent-run-replayer | Replay sanitized agent event traces against mock tools for debugging. |
| ai-task-routing-benchmark | Compare routing policies on labeled task sets and report errors. |

### Batch 26 - AI observability

| Repository | Original purpose |
|---|---|
| ai-trace-viewer | Inspect local model/tool call traces with parent-child relationships. |
| ai-prompt-version-registry | Store prompt revisions and annotate deployment changes. |
| ai-quality-drift-reporter | Compare evaluation metrics across dated model runs. |
| ai-redaction-aware-logger | Filter configured sensitive fields from structured model-call logs. |
| ai-failure-taxonomy-dashboard | Group model and tool failures into operational categories. |

### Batch 27 - Retrieval augmented generation

| Repository | Original purpose |
|---|---|
| ai-rag-answer-attribution | Attribute answer sentences to retrieved document spans. |
| ai-rag-query-rewriter-lab | Evaluate query rewriting against fixed retrieval outcomes. |
| ai-rag-context-budgeter | Select evidence passages under a configurable context budget. |
| ai-rag-freshness-monitor | Compare indexed source timestamps against freshness policy. |
| ai-rag-no-answer-evaluator | Test whether a system abstains when evidence is insufficient. |

### Batch 28 - Audio and speech

| Repository | Original purpose |
|---|---|
| ai-transcription-review-queue | Compare transcription hypotheses with human-corrected segments. |
| ai-meeting-action-extractor | Extract proposed meeting actions into a reviewable structured list. |
| ai-audio-chunking-tool | Prepare long audio for provider limits while preserving timestamps. |
| ai-speech-quality-evaluator | Score speech output metadata and human ratings across sample sets. |
| ai-voice-command-eval-kit | Evaluate voice command recognition against labeled utterances. |

### Batch 29 - Image and document understanding

| Repository | Original purpose |
|---|---|
| ai-document-field-reviewer | Extract document fields into a human-verifiable review interface. |
| ai-image-caption-eval | Compare image caption quality against a versioned rubric. |
| ai-chart-data-verifier | Check extracted chart values against manually supplied reference data. |
| ai-ocr-correction-workbench | Align OCR text with page regions and collect corrections. |
| ai-visual-diff-explainer | Summarize visual differences between two user-provided screenshots. |

### Batch 30 - AI coding productivity

| Repository | Original purpose |
|---|---|
| ai-code-change-risk-scorer | Explain change-risk signals from a diff without auto-approving changes. |
| ai-test-case-drafter | Draft tests from behavior descriptions and repository conventions. |
| ai-codebase-question-bench | Evaluate answers to repository questions against source citations. |
| ai-pr-summary-generator | Create evidence-linked pull request summaries from a local diff. |
| ai-refactor-suggestion-ranker | Rank proposed refactors by impact, scope, and verification cost. |

### Batch 31 - Education and learning

| Repository | Original purpose |
|---|---|
| ai-personal-study-planner | Convert learner goals into adjustable study sessions and review dates. |
| ai-code-explanation-workbench | Generate source-linked explanations at configurable skill levels. |
| ai-quiz-from-notes | Draft quizzes from local notes with answer evidence references. |
| ai-language-practice-coach | Create practice prompts with user-controlled correction modes. |
| ai-learning-progress-reviewer | Summarize learner self-assessments without inferring sensitive traits. |

### Batch 32 - Research and reading

| Repository | Original purpose |
|---|---|
| ai-paper-reading-queue | Organize papers and extract user-reviewed research questions. |
| ai-literature-matrix | Build a source-linked comparison matrix from supplied paper notes. |
| ai-claim-evidence-notebook | Track claims, quotations, source links, and review status. |
| ai-research-question-refiner | Produce alternative research questions with scope tradeoffs. |
| ai-reading-session-summarizer | Summarize user annotations while preserving source locations. |

### Batch 33 - Writing and content workflows

| Repository | Original purpose |
|---|---|
| ai-style-guide-checker | Compare drafts with a configurable editorial style guide. |
| ai-content-brief-builder | Turn approved audience and goals into a reviewable content brief. |
| ai-fact-check-workbench | Track factual claims and evidence links for editorial review. |
| ai-document-change-explainer | Explain differences between document revisions using local diffs. |
| ai-accessible-language-reviewer | Flag jargon and sentence complexity with configurable rules. |

### Batch 34 - Customer support tools

| Repository | Original purpose |
|---|---|
| ai-support-reply-drafter | Draft responses from approved knowledge snippets for agent review. |
| ai-ticket-topic-tagger | Classify support tickets with transparent labels and confidence output. |
| ai-support-knowledge-gap | Find recurring questions without matching help-center articles. |
| ai-ticket-similarity-search | Retrieve similar resolved tickets from a local indexed dataset. |
| ai-support-quality-sampler | Select conversations for human quality review using explicit criteria. |

### Batch 35 - Personal productivity

| Repository | Original purpose |
|---|---|
| ai-inbox-triage-assistant | Organize user-selected messages into configurable action categories. |
| ai-calendar-prep-brief | Build meeting briefs from explicitly selected notes and calendar metadata. |
| ai-task-dependency-planner | Identify prerequisites and parallelizable work from a task list. |
| ai-personal-knowledge-capture | Convert user notes into tagged, searchable local records. |
| ai-weekly-work-review | Summarize user-selected completed work and open follow-ups. |

### Batch 36 - Structured business workflows

| Repository | Original purpose |
|---|---|
| ai-procurement-comparison | Compare vendor proposals against user-defined requirements and evidence. |
| ai-policy-change-summarizer | Explain changes between policy versions with cited sections. |
| ai-contract-clause-index | Search user-provided contracts by clause type with source citations. |
| ai-expense-description-helper | Normalize expense descriptions without making reimbursement decisions. |
| ai-business-process-mapper | Convert stakeholder notes into editable process diagrams and gaps. |

### Batch 37 - Accessibility and inclusion

| Repository | Original purpose |
|---|---|
| ai-alt-text-review-studio | Draft and review image alt text with context and user approval. |
| ai-caption-quality-checker | Check subtitle files for timing, length, and readability issues. |
| ai-plain-language-transformer | Suggest simpler wording while preserving required terminology. |
| ai-accessibility-feedback-triage | Group user-reported accessibility issues into reviewable themes. |
| ai-multilingual-glossary-tool | Maintain approved term mappings across translation workflows. |

### Batch 38 - Privacy and governance utilities

| Repository | Original purpose |
|---|---|
| ai-model-card-builder | Create model documentation from explicit configuration and evaluation data. |
| ai-dataset-provenance-ledger | Track source, license, transformations, and approval for datasets. |
| ai-retention-policy-checker | Compare configured storage behavior with an organization policy file. |
| ai-consent-record-helper | Validate consent metadata completeness without making legal determinations. |
| ai-human-review-sampler | Select outputs for review using documented risk and sampling rules. |

### Batch 39 - Open data and public information

| Repository | Original purpose |
|---|---|
| ai-public-document-explainer | Summarize public documents with page and paragraph citations. |
| ai-open-data-schema-helper | Suggest schemas for open datasets and validate sample rows. |
| ai-civic-feedback-cluster | Cluster public feedback into transparent, reviewable themes. |
| ai-public-meeting-notes | Organize supplied public-meeting transcripts into sourced topic notes. |
| ai-open-data-change-alert | Describe changes between dated public dataset snapshots. |

### Batch 40 - AI developer infrastructure

| Repository | Original purpose |
|---|---|
| ai-mock-model-server | Provide deterministic local model responses for integration tests. |
| ai-provider-contract-suite | Run the same compatibility suite against configured model adapters. |
| ai-prompt-package-manager | Version and validate reusable prompt assets with metadata. |
| ai-local-evaluation-runner | Run offline evaluation datasets and export machine-readable results. |
| ai-agent-tool-simulator | Simulate tool outputs and failure modes for agent workflow tests. |

## Delivery rules

1. Implement in numbered batches of five and test the full batch before creating
   public repositories.
2. Keep each project independent; share only clearly licensed standards and
   original utility code, not copied repository implementations.
3. Use public APIs only when appropriate; provide mock/local test adapters and
   never require a committed credential.
4. Add README, MIT license, tests, CI, usage examples, and `.env.example` only
   where configuration is needed.
5. Update the master portfolio registry with publication URL and CI result only
   after verification.
6. Current GitHub App access has returned 403 when creating public repositories.
   Local work can continue, but public publication requires an authorized
   installation or manual repository creation and push.
