<p align="center">
  <img src="./assets/profile-banner.svg" alt="Sunnat Chorshamov — Backend Developer and Go Engineer" width="100%">
</p>

<p align="center">
  <img src="./assets/typing.svg" alt="Backend Developer | Go | REST APIs" width="100%">
</p>

<p align="center">
  <a href="https://chorshamov.uz">Website</a> ·
  <a href="https://github.com/sunnat-acm?tab=repositories">Repositories</a> ·
  <a href="https://t.me/sunnat_acm">Telegram</a> ·
  <a href="https://instagram.com/sunnat_acm">Instagram</a>
</p>

## About

I’m **Sunnat Chorshamov**, a backend developer from Uzbekistan focused on Go,
REST APIs, and practical developer tools. I enjoy building small, documented
services, integrating public APIs, and improving projects through tests and CI.

- **Primary:** Go and backend/API development
- **Also working with:** Python, PHP, JavaScript/Node.js, SQL
- **Databases and tooling:** MySQL, PostgreSQL, SQLite, Redis, Docker, Linux, GitHub Actions
- **Website:** [chorshamov.uz](https://chorshamov.uz)

## Technology stack

<p align="center">
  <img src="./assets/tech-stack.svg" alt="Go, REST APIs, Python, PHP, Node.js, PostgreSQL, MySQL, SQLite, Redis, Docker, Linux, and GitHub Actions" width="100%">
</p>

## Featured projects

### Public API integrations

- **[go-currency-api](https://github.com/sunnat-acm/go-currency-api)** — Frankfurter-backed currency conversion. `GET /convert?from=USD&to=EUR&amount=10`
- **[go-crypto-tracker](https://github.com/sunnat-acm/go-crypto-tracker)** — CoinGecko cryptocurrency prices. `GET /price?coin=bitcoin&vs=usd`
- **[go-github-analyzer](https://github.com/sunnat-acm/go-github-analyzer)** — Public GitHub repository lookup. `GET /repository?owner=golang&repo=go`
- **[go-country-api](https://github.com/sunnat-acm/go-country-api)** — REST Countries data. `GET /country?name=Japan`
- **[go-ip-geolocation](https://github.com/sunnat-acm/go-ip-geolocation)** — ipapi.co geolocation lookup. `GET /lookup?ip=8.8.8.8`

### Developer utilities

- **[go-file-converter](https://github.com/sunnat-acm/go-file-converter)** — Text encoding and hashing. `POST /convert` with `{"text":"hello","format":"sha256"}`
- **[go-developer-toolkit](https://github.com/sunnat-acm/go-developer-toolkit)** — Encoding and timestamp utilities. `GET /encode?text=hello`

### Backend patterns and experiments

- [go-analytics-api](https://github.com/sunnat-acm/go-analytics-api) — lightweight in-memory event collection and summary endpoint.
- [go-api-monitor](https://github.com/sunnat-acm/go-api-monitor) — HTTP endpoint checks with latency and status reporting.
- [go-ai-chat-api](https://github.com/sunnat-acm/go-ai-chat-api) — chat endpoint scaffold with a local fallback; a hosted model provider is not integrated.

## Architecture

Public API integrations use a small Go HTTP service between the caller and the
upstream data provider:

<p align="center">
  <img src="./assets/api-architecture.svg" alt="Client to Go REST API to public upstream API architecture" width="100%">
</p>

Local developer utilities validate a request, perform a standard-library
operation, and return a JSON result:

<p align="center">
  <img src="./assets/toolkit-architecture.svg" alt="Client to Go utility API to JSON result architecture" width="100%">
</p>

## GitHub statistics

The cards below are generated from GitHub’s public REST API and refreshed daily
by [a repository workflow](./.github/workflows/update-profile-cards.yml). No
stars, followers, or activity counts are hard-coded.

<p align="center">
  <img src="./assets/stats.svg" alt="Public repositories, their stars, and followers from GitHub" width="100%">
</p>

## Recent public activity

This 90-day graph is generated from events returned by GitHub’s public events
API. It represents **recent public events**, not the complete contribution
calendar or private contribution totals. GitHub’s full contribution calendar is
available on [my profile page](https://github.com/sunnat-acm).

<p align="center">
  <img src="./assets/activity.svg" alt="Recent public GitHub activity, based on public events from the last 90 days" width="100%">
</p>

## Contact

- Website: [chorshamov.uz](https://chorshamov.uz)
- GitHub: [@sunnat-acm](https://github.com/sunnat-acm)
- Telegram: [@sunnat_acm](https://t.me/sunnat_acm)
- Instagram: [@sunnat_acm](https://instagram.com/sunnat_acm)

Portfolio tracking: [project registry](PORTFOLIO.md) · [Claude Skills and AI roadmap](AI-ROADMAP-200.md)

---

<p align="center"><sub>Building useful software, one well-tested change at a time.</sub></p>
