---
name: contributing_generator
description: Generate a concise CONTRIBUTING guide from an existing software repository. Use when Codex is asked to create, rewrite, standardize, or improve contributor documentation, onboarding notes for developers, pull request guidance, testing expectations, code style rules, or local contribution workflow instructions.
---

# Contributing Generator

Generate a repository CONTRIBUTING guide by inspecting the project first and writing only what the repository supports.

Use the bundled files intentionally:

- Use `assets/contributing-template.md` as the output skeleton.
- Use `references/innohub_backend_CONTRIBUTING.md` as a style and completeness reference, not as content to copy.

## Workflow

1. Inspect the repository before drafting.
2. Identify the development workflow from manifests, task runners, CI files, lint or format config, tests, and any existing docs.
3. Extract the minimum contributor expectations the repository actually shows, such as setup, testing, formatting, branch or PR conventions, and review signals.
4. Treat any existing `CONTRIBUTING*` files as source material only; do not modify, overwrite, or replace them.
5. Fill every template section with repository-specific content, or explicitly state that the detail is not clearly documented.
6. Write the result to a new Markdown file.
7. Run `scripts/check_contributing_sections.py <path-to-generated-contributing>` after drafting.
8. Fix every missing section reported by the validator before returning the guide.

## Section Guidance

### Getting Started

Summarize the shortest reliable path for a contributor to install dependencies, configure the project, and run it locally.

### Development Workflow

Describe how contributors should make changes, run the project, and prepare work for review. Prefer concrete commands over generic advice.

### Quality Checks

List the real validation commands that appear available, such as tests, linters, formatters, type checks, or build steps.

### Pull Requests

Document PR expectations only when the repository shows them in CI, templates, branch naming, commit conventions, or existing docs. If they are not clearly documented, say so plainly.

### Notes For Contributors

Capture important caveats such as generated files, environment-sensitive behavior, required services, or directories that deserve extra care.

## Minimum Inspection Targets

Check the most relevant files that exist in the repository:

- Existing `README*` and `CONTRIBUTING*` files
- Dependency manifests such as `package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, or `pom.xml`
- Tooling and automation such as CI workflows, Makefiles, Docker files, lint config, formatter config, and test config
- Pull request templates, issue templates, commit hooks, or contribution-related docs

## Quality Bar

- Do not invent workflows, commands, review rules, or team policies.
- Keep the guide short and action-oriented.
- Prefer facts that can be traced to the repository.
- Preserve uncertainty honestly when the repository does not document a policy.
- Never modify an existing `CONTRIBUTING*` file.

## Output Rules

- Produce a complete Markdown guide using the template in `assets/contributing-template.md`.
- Always write the result to a new file rather than modifying an existing `CONTRIBUTING*` file.
- Replace placeholders with repository-specific content.
- If information is unavailable, say `Not clearly documented in the repository.` and move on.

## Validation

After drafting the guide, run `scripts/check_contributing_sections.py <path-to-generated-contributing>` to confirm that all required sections are present.

If the validator reports missing sections, update the guide and run the validator again before returning the final result.
