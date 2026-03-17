---
name: readme_generator
description: Generate structured README files from existing software repositories. Use when Codex is asked to create, rewrite, standardize, or improve a project README by inspecting the codebase, configuration, scripts, endpoints, setup steps, environment variables, or operational behavior. Also use when the user wants a README that follows the bundled template or wants an existing README normalized into a consistent house format.
---

# README Generator

Generate a repository README by inspecting the project first and writing only what the repository supports.

Use the bundled files intentionally:

- Use `assets/readme-template.md` as the output skeleton.
- Use `references/innohub_backend_README.md` as a style and completeness reference, not as content to copy.

## Workflow

1. Inspect the repository before drafting.
2. Identify the project name from the existing README, package metadata, app title, or repository folder name.
3. Discover the core purpose from source files, configuration, routes, entrypoints, tests, and scripts.
4. Extract setup and run commands from package manifests, Makefiles, Docker files, task runners, CI files, or existing docs.
5. Extract required secrets and environment variables from `.env.example`, config files, settings modules, deployment files, and secret-loading utilities.
6. Identify endpoints only when the repository actually exposes callable routes, handlers, controllers, RPC methods, or function triggers.
7. Treat any existing `README*` files as source material only; do not modify, overwrite, or replace them.
8. Fill every template section with repository-specific content in a new Markdown file, or explicitly state that a section is not applicable.
9. Run `scripts/check_readme_sections.py <path-to-generated-readme>` after drafting.
10. Fix every missing section reported by the validator before returning the README.

## Section Guidance

### Project Name

Use the real project name. Follow it with a single intro sentence that explains what the project is in plain language.

### Overview

Summarize the system's purpose and the main responsibilities it owns. Prefer concrete behavior over marketing language.

### Main Workflows

Describe the primary flows a developer or operator should understand. Use short ordered steps when there is a real sequence.

### Endpoints

List routes, handlers, functions, jobs, or triggers that external callers or operators can invoke. Include method or trigger type when it is discoverable. If the project has no meaningful endpoints, say so plainly.

### Project Structure

Summarize the important top-level directories and files. Do not exhaustively document every file.

### Prerequisites

List required runtimes, CLIs, services, drivers, accounts, or network access needed to run the project locally.

### Local Setup

Write the shortest reliable local setup path. Include install, configuration, and startup steps in order.

### Required Secrets / Environment Variables

List only variables that appear required or strongly implied by the repository. Group related values when helpful. If the exact names are unknown, say that clearly instead of inventing them.

### Development Commands

Include the main commands for running, testing, linting, building, or formatting when they exist.

### Operational Notes

Capture important warnings, runtime behaviors, deployment caveats, destructive workflows, background jobs, or environment-sensitive behavior.

## Quality Bar

- Do not invent architecture, commands, dependencies, endpoints, or secrets.
- Do not copy the reference README verbatim.
- Keep the README concise but concrete.
- Prefer facts that can be traced to the repository.
- Preserve uncertainty honestly when the repo is incomplete or ambiguous.
- Keep headings aligned to the template unless the user explicitly asks for a different format.
- Never modify an existing `README.md` or other `README*` file in the repository.

## Minimum Inspection Targets

Check the most relevant files that exist in the repository:

- Existing `README*` files
- Dependency manifests such as `package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, or `pom.xml`
- Runtime and tool config such as `.env.example`, `docker-compose.yml`, `Dockerfile`, `Makefile`, CI workflows, or framework config
- Application entrypoints, route definitions, controllers, handlers, or function registration files
- Test folders and developer tooling config

## Output Rules

- Produce a complete Markdown README using the template in `assets/readme-template.md`.
- Always write the result to a new file rather than modifying an existing `README*` file.
- Replace placeholders with repository-specific content.
- Omit filler phrases like `[content]`.
- If information is unavailable, say `Not clearly documented in the repository.` and move on.

## Validation

After drafting the README, run `scripts/check_readme_sections.py <path-to-generated-readme>` to confirm that all required sections are present.

If the validator reports missing sections, update the README and run the validator again before returning the final result.
