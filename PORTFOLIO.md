# Sunnat Chorshamov - Portfolio Registry

This is the source of truth for planned and published projects. Check it before
starting work to avoid duplicate repository names or project concepts.

## Long-term target: 500+ public repositories

- Current account inventory: 13 public repositories and 1 private repository.
- Current project roadmap: 22 Go projects, 75 Python/PHP/Node.js projects, and
  200 Claude Skills/AI projects.
- Ten of the Go projects are already public; completing the current roadmap
  would bring the account to approximately 300 public repositories.
- Add at least 200 more distinct project concepts to reach 500. Continue in
  five-repository batches and count only published, tested, functional projects.
- The current session's GitHub App has returned 403 when creating additional
  public repositories. This is a session token limitation, not evidence about
  the account owner's own GitHub permissions.

## Current Go portfolio (22 projects)

| Repository | Focus | Status |
|---|---|---|
| go-weather-api | Open-Meteo weather API | Published; CI passing |
| go-currency-api | Frankfurter currency conversion | Published; CI passing |
| go-crypto-tracker | CoinGecko market prices | Published; CI passing |
| go-url-shortener | URL shortening and redirects | Local implementation; publication blocked |
| go-github-analyzer | GitHub repository insights | Published; CI passing |
| go-qr-generator | QR code generation | Local implementation; publication blocked |
| go-ip-geolocation | IP geolocation | Published; CI passing |
| go-telegram-bot-framework | Telegram webhook/update handling | Local implementation; publication blocked |
| go-news-aggregator | Hacker News stories | Local implementation; publication blocked |
| go-movie-api | TVMaze show search | Local implementation; publication blocked |
| go-country-api | REST Countries lookup | Published; CI passing |
| go-json-toolkit | JSON validation/formatting | Local implementation; publication blocked |
| go-password-generator | Secure password generation | Local implementation; publication blocked |
| go-file-converter | Base64 and SHA-256 conversion | Published; CI passing |
| go-radio-directory | Radio Browser search | Local implementation; publication blocked |
| go-analytics-api | In-memory event collection | Published; CI passing |
| go-ai-chat-api | Chat API adapter scaffold | Published; CI passing |
| go-rest-api-starter | User CRUD starter | Local implementation; publication blocked |
| go-developer-toolkit | Encoding/timestamp utilities | Published; CI passing |
| go-api-monitor | HTTP endpoint checks | Published; CI passing |
| go-webhook-service | Webhook receipt and listing | Local implementation; publication blocked |
| go-uptime-monitor | Uptime checks and latest status | Local implementation; publication blocked |

All 22 local projects passed `go test ./...`, `go vet ./...`, and `go build ./...`.
Only the 10 marked published were verified on GitHub. Creation of the remaining
12 public repositories is blocked by the current GitHub App installation scope
(GitHub API returns 403). Do not mark the remaining projects published until
their code is pushed and verified.

## Claude Skills and AI portfolio

The separate [AI-ROADMAP-200.md](AI-ROADMAP-200.md) tracks 100 Claude-compatible
skills and 100 AI applications in 40 batches of five. The first five original
skill packages are implemented locally and their Python tests pass. They are
not published because the current GitHub App repository-creation permission
returns 403. The roadmap is informed by popular open-source themes; no project
code is copied.

## Next 75 projects

Implement and publish in batches of five. Each project must have its own design,
README, MIT license, tests, CI, and a passing local build before publication.
Use real public APIs only when they materially improve the project; otherwise
make the project useful without external credentials.

### Python (25)

| # | Repository | Distinct project purpose |
|---:|---|---|
| 1 | py-rss-digest | Aggregate RSS/Atom feeds into a scheduled email digest; test parsing with local fixtures. |
| 2 | py-pdf-metadata-auditor | Batch inspect PDF metadata and report missing or inconsistent fields. |
| 3 | py-csv-profiler | Profile large CSV files with streaming statistics and schema drift reports. |
| 4 | py-openapi-diff | Compare OpenAPI documents and flag breaking contract changes. |
| 5 | py-markdown-link-checker | Validate local and remote Markdown links with caching and bounded concurrency. |
| 6 | py-git-changelog | Generate release notes from conventional commits and tags. |
| 7 | py-sql-migration-linter | Detect unsafe or inconsistent SQL migration patterns without executing migrations. |
| 8 | py-package-license-auditor | Inventory Python dependencies and produce SPDX-compatible license reports. |
| 9 | py-image-metadata-cleaner | Remove configurable metadata from user-owned image files and preserve originals safely. |
| 10 | py-dataset-quality | Find nulls, duplicates, outliers, and type inconsistencies in tabular datasets. |
| 11 | py-ical-availability | Merge iCalendar feeds and expose conflict/availability summaries. |
| 12 | py-log-anomaly-summarizer | Parse structured logs and summarize frequency changes with transparent heuristics. |
| 13 | py-docker-compose-validator | Validate Compose files for common configuration errors and best practices. |
| 14 | py-localization-auditor | Compare translation catalogs and report missing or unused message keys. |
| 15 | py-database-backup-verifier | Verify backup checksums, manifests, and restore-test metadata. |
| 16 | py-async-job-queue | Small durable SQLite-backed async job queue with retries and visibility timeouts. |
| 17 | py-s3-cost-inventory | Summarize object storage inventory CSVs by prefix, age, and storage class. |
| 18 | py-pypi-release-watch | Track selected PyPI packages and report version changes via public JSON API. |
| 19 | py-github-license-report | Build a license inventory from selected public GitHub repositories. |
| 20 | py-privacy-data-mapper | Inspect application schemas and create a human-reviewable personal-data map. |
| 21 | py-config-schema-checker | Validate layered TOML/YAML/JSON configuration against typed schemas. |
| 22 | py-ssh-config-linter | Parse SSH client config and identify portability and maintainability issues. |
| 23 | py-translation-memory | Search and reuse local translation pairs using SQLite and fuzzy matching. |
| 24 | py-archive-integrity-checker | Verify archive contents, checksums, and path safety before extraction. |
| 25 | py-cloud-cost-csv | Normalize cloud billing exports into provider-neutral monthly cost reports. |

### PHP (25)

| # | Repository | Distinct project purpose |
|---:|---|---|
| 1 | php-invoice-api | Create, calculate, and export invoices with tax and currency-safe decimals. |
| 2 | php-library-catalog | REST API for books, authors, lending, and overdue inventory. |
| 3 | php-booking-api | Resource availability and reservation API with conflict-safe persistence. |
| 4 | php-feature-flags | Environment-aware feature flag service with deterministic user targeting. |
| 5 | php-translation-catalog | Manage versioned translation messages and locale fallback rules. |
| 6 | php-signed-downloads | Short-lived signed links for authorized file downloads. |
| 7 | php-audit-ledger | Append-only audit event API with actor, timestamp, and correlation metadata. |
| 8 | php-email-template-preview | Render and preview versioned email templates using sample data. |
| 9 | php-payment-event-inbox | Validate and deduplicate payment-provider event payloads in a testable inbox. |
| 10 | php-tenant-quota-service | Track per-tenant usage limits and expose quota consumption endpoints. |
| 11 | php-content-calendar | Schedule, list, and publish content records with timezone-aware rules. |
| 12 | php-inventory-ledger | Record stock movements and calculate auditable on-hand quantities. |
| 13 | php-sitemap-builder | Generate XML sitemaps from application routes and content records. |
| 14 | php-rate-limit-middleware | Reusable PSR-15 rate limiting middleware with pluggable storage. |
| 15 | php-queue-inspector | Inspect, retry, and summarize jobs from a local queue backend. |
| 16 | php-support-inbox | Minimal ticketing API with assignment, status transitions, and comments. |
| 17 | php-data-exporter | Stream large database exports to CSV/NDJSON with bounded memory. |
| 18 | php-upload-policy | Validate upload size, MIME, extension, and storage policy before acceptance. |
| 19 | php-policy-engine | Evaluate declarative allow/deny rules with explainable decision traces. |
| 20 | php-cache-control-inspector | Middleware and CLI for inspecting HTTP cache headers and directives. |
| 21 | php-pg-query-metrics | Collect safe PostgreSQL query timing summaries from application instrumentation. |
| 22 | php-address-normalizer | Normalize postal addresses through configurable adapters and test fixtures. |
| 23 | php-coupon-engine | Validate discount rules, usage limits, and cart eligibility. |
| 24 | php-maintenance-window | Publish planned maintenance windows with timezone-aware status pages. |
| 25 | php-schema-change-log | Record and display application schema version history and deployment notes. |

### JavaScript / Node.js (25)

| # | Repository | Distinct project purpose |
|---:|---|---|
| 1 | node-openapi-mock | Serve deterministic mock responses generated from OpenAPI contracts. |
| 2 | node-websocket-presence | Presence and room membership service with heartbeat expiration. |
| 3 | node-graphql-cost-guard | Estimate GraphQL query complexity and enforce configurable budgets. |
| 4 | node-i18n-key-extractor | Extract translation keys from JS/TS sources and compare locale catalogs. |
| 5 | node-sourcemap-explorer | Inspect source maps locally and report bundle/module size attribution. |
| 6 | node-release-notes | Generate changelogs from conventional commits with interactive review. |
| 7 | node-streaming-csv-api | Parse, validate, and transform CSV streams without loading full files. |
| 8 | node-email-template-lab | Preview responsive email templates with fixtures and generated screenshots. |
| 9 | node-browser-storage-audit | Inspect browser storage usage and export a local privacy report. |
| 10 | node-static-asset-manifest | Produce content-hashed asset manifests and integrity metadata. |
| 11 | node-feature-flag-sdk | Typed client and local evaluation engine for feature flags. |
| 12 | node-pg-pool-observer | Instrument PostgreSQL pool wait, saturation, and connection lifecycle metrics. |
| 13 | node-oauth-device-flow-demo | Standards-based OAuth device authorization client with a mock provider for tests. |
| 14 | node-web-performance-budget | Compare Lighthouse/Web Vitals JSON reports against repository budgets. |
| 15 | node-package-health-report | Summarize package scripts, release age, license, and dependency metadata. |
| 16 | node-graphql-schema-registry | Version GraphQL schemas and detect breaking changes in CI. |
| 17 | node-local-webhook-workbench | Local webhook event inbox and replay UI using synthetic/test payloads. |
| 18 | node-redis-cache-middleware | Cache middleware with TTL, invalidation, and a memory test adapter. |
| 19 | node-playwright-route-fixtures | Reusable browser test fixtures that record and replay sanitized HTTP responses. |
| 20 | node-coverage-diff | Report changed-line test coverage differences for pull requests. |
| 21 | node-config-contract | Validate environment variables against typed schemas and produce safe diagnostics. |
| 22 | node-calendar-feed | Generate filtered iCalendar feeds from JSON event sources. |
| 23 | node-signed-upload-service | Issue constrained object-storage upload policies with an injectable storage adapter. |
| 24 | node-api-pagination-client | Reusable REST pagination client with retries, cancellation, and rate-limit awareness. |
| 25 | node-service-catalog | Maintain a versioned service catalog with ownership and endpoint health metadata. |

## Batching and acceptance

- Batches 1-5: Python projects 1-25.
- Batches 6-10: PHP projects 1-25.
- Batches 11-15: Node.js projects 1-25.
- Every five-project batch gets a duplication review against this registry before implementation.
- A repository is not marked complete until tests/build pass, CI is green, and its public URL is verified.
- Track repository URLs, default branches, CI result, test command, API dependencies, and publication date here.

## Later technology tracks

These are idea pools, not yet committed repository names. Give each a separate
duplicate review before adding it to the registry.

- **Rust:** async service template, terminal log explorer, SQLite migration checker,
  configuration validator, static asset server.
- **TypeScript:** typed API client generator, schema evolution checker, event
  contract toolkit, worker queue, monorepo dependency graph.
- **Java:** Spring Boot observability starter, batch file processor, feature-flag
  evaluator, JDBC migration verifier, API contract test harness.
- **C++:** fast CSV profiler, structured log parser, image metadata inspector,
  embedded HTTP health service, binary format reader.
- **C#:** ASP.NET rate-limit middleware, background job dashboard, configuration
  auditor, OpenAPI compatibility checker, data export service.
- **Ruby:** Rails audit trail, background-job retry dashboard, localization
  checker, CSV import pipeline, release note generator.
- **Dart:** CLI configuration validator, offline-first sync demo, package health
  reporter, calendar feed parser, API client generator.
- **Swift:** macOS menu-bar API status client, local document indexer, privacy
  manifest checker, structured log viewer, offline reading list.
- **Kotlin:** coroutine job scheduler, Ktor service starter, Gradle dependency
  report, Android network inspector, SQL migration verifier.
- **AI/ML:** evaluation dataset harness, prompt regression tester, model usage
  cost reporter, retrieval quality benchmark, local embedding index.
- **DevOps:** deployment checklist runner, container SBOM reporter, CI duration
  analyzer, config drift reporter, backup restore drill tracker.
- **Other:** Elixir/OTP notification service, Scala stream validator, Lua
  developer CLI, Zig file inspector, R data quality reporter.
