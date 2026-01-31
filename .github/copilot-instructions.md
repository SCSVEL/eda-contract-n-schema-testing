<!-- Purpose: guidance for AI coding agents to quickly discover and work in this repository. -->
# Copilot / AI Agent Instructions

This file helps AI coding agents become productive in this repository. If the repository already contains concrete files (package manifests, source roots, CI workflows), update the placeholders below with the discovered values.

1. Quick discovery
- Search for language manifests and CI: `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `pom.xml`, `build.gradle`, `Dockerfile`, and `.github/workflows/*.yml`.
- Identify service roots by looking for top-level folders named `src`, `cmd`, `app`, `services`, or `packages`.
- Locate entrypoints: files named `main.go`, `server.js`, `app.py`, `index.js`, `bin/*`, or files referenced in `package.json` `scripts`.

2. Architecture to document (fill these after inspection)
- Primary language(s): <replace-with-detected-lang>
- Major components and folders: e.g. `services/*` (microservices), `packages/*` (monorepo packages), `web/` (frontend), `api/` (backend).
- How components communicate: (HTTP REST, gRPC, message bus like Kafka/RabbitMQ, DB replicas, etc.)
- Typical data flow and why: briefly explain request path and any RPC/queue patterns.

3. Build / Run / Test workflows (how to determine)
- For Node: read `package.json` -> use the `scripts` section (e.g. `npm install` then `npm run build` / `npm test`). Prefer `pnpm` or `yarn` if lockfiles (`pnpm-lock.yaml`, `yarn.lock`) exist.
- For Python: if `pyproject.toml` or `setup.cfg` exist, prefer `python -m pip install -e .` or `poetry install`; tests run with `pytest` if present.
- For Go/Rust/Java: use `go build`, `cargo build`, `mvn/gradle` respectively.
- For Dockerized services: check `Dockerfile` / `docker-compose.yml` and `.github/workflows` for CI steps to mirror locally.

4. Project-specific conventions to record
- Lint/format tools to run (look for `.eslintrc`, `prettierrc`, `pyproject.toml:[tool.black]`, etc.).
- Commit / PR checks: inspect `.github/workflows` for required checks, test matrix, and node/python versions.
- Environment management: note presence of `.env.example`, `terraform/` or `k8s/` manifests and where secrets are expected.

5. Integration points and external deps
- Search code for HTTP hostnames, SDK initializers (AWS/GCP clients), and infra files (`terraform/`, `pulumi/`, `cloudformation/`, `k8s/`).
- If the repo references external services, record required env vars and sample values in `README` or `ci` workflows.

6. When updating this file (merge guidance)
- If an existing `.github/copilot-instructions.md` exists, preserve the top-level intent and append a short `Repository-specific findings` section listing detected manifests, root packages, and exact run/test commands.
- Keep content concise: 20–50 lines focused on actionable steps and concrete commands.

7. If the repository appears empty or minimal (no manifests detected)
- Report back asking for either: a) the intended language/runtime, b) the primary entrypoint(s), or c) a sample `README` describing how developers build/run the project.

Repository-specific example snippets to add after inspection:
- Detected package manager: `pnpm` -> install: `pnpm install`
- Tests: `cd api && pytest -q` or `cd web && npm run test -- --watchAll=false`
- Local dev: `docker-compose up --build` (if `docker-compose.yml` present)

If any instructions are unclear or key files are missing, stop and ask the repository owner for the missing details before making behavioral changes.
