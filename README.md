# Laravel Rust Packages by Byteminus

Browse 20 open-source Laravel Rust packages for HTTP responses, data exchange, application setup, and operations. Find usage examples, installation instructions, and releases.

[Browse the package directory](https://byteminus.github.io/laravel-rust-packages/)

## HTTP responses

| Package | What it does |
| --- | --- |
| [Accept Negotiation](https://github.com/byteminus/laravel-accept-negotiation) | Choose the best response media type from an HTTP Accept header, with quality weights and wildcards. |
| [Cache Control](https://github.com/byteminus/laravel-cache-control) | Build typed Cache-Control policies with conservative defaults for cookie and error responses. |
| [ETag](https://github.com/byteminus/laravel-etag) | Apply conditional HTTP requests with ETag and If-None-Match support for Laravel Rust responses. |
| [Link Header](https://github.com/byteminus/laravel-link-header) | Build structured HTTP Link headers for pagination and related resources. |
| [Locale Negotiation](https://github.com/byteminus/laravel-locale-negotiation) | Match weighted Accept-Language preferences to supported locales in Laravel Rust middleware. |
| [Problem Details](https://github.com/byteminus/laravel-problem-details) | Render typed Laravel Rust errors as RFC 9457 Problem Details JSON. |
| [Request ID](https://github.com/byteminus/laravel-request-id) | Generate and propagate correlation IDs through Laravel Rust and Tower middleware. |

## Data exchange

| Package | What it does |
| --- | --- |
| [CSV Export](https://github.com/byteminus/laravel-csv-export) | Stream CSV rows with optional spreadsheet formula protection for user-supplied fields. |
| [CSV Import](https://github.com/byteminus/laravel-csv-import) | Parse bounded CSV uploads into typed records and report row-level validation errors. |
| [Page Window](https://github.com/byteminus/laravel-page-window) | Validate one-based page parameters and cap offsets before querying a database. |

## Application setup

| Package | What it does |
| --- | --- |
| [Config Validation](https://github.com/byteminus/laravel-config-validation) | Collect configuration failures during Laravel Rust startup so operators can fix them together. |
| [Event Schema](https://github.com/byteminus/laravel-event-schema) | Validate typed, versioned event envelopes and dispatch them through Laravel Rust events. |
| [Feature Snapshots](https://github.com/byteminus/laravel-feature-snapshots) | Capture and compare deterministic Laravel Rust feature-flag snapshots. |

## Operations

| Package | What it does |
| --- | --- |
| [ByteGuard](https://github.com/byteminus/byteguard) | Compare declared route authorization with a reviewed baseline in CI. Includes a Laravel Rust route-list adapter. |
| [Health Check](https://github.com/byteminus/laravel-health-check) | Run concurrent, deadline-bound readiness checks with Laravel application context. |
| [Job Drift](https://github.com/byteminus/laravel-job-drift) | Measure Laravel Rust queue start delays and distinguish early starts from clock skew. |
| [Maintenance Response](https://github.com/byteminus/laravel-maintenance-response) | Return controlled HTTP 503 maintenance responses with Retry-After and no-store policies. |
| [Query Budget](https://github.com/byteminus/laravel-query-budget) | Count database queries in Laravel Rust tests and identify calls that exceed a query budget. |
| [Readiness Probe Client](https://github.com/byteminus/laravel-readiness-probe-client) | Read bounded readiness reports from a configured service endpoint. |
| [Server Timing](https://github.com/byteminus/laravel-server-timing) | Append response-header latency as an HTTP Server-Timing metric without overwriting existing metrics. |

## Install

Open the package README for the Cargo command and an example. Releases are available through GitHub tags. Check the individual package for its Rust toolchain requirement and supported Laravel Rust version.

These packages are community-maintained by Byteminus. Each package uses the MIT license.
