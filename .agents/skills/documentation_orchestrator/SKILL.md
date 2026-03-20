---
name: documentation_orchestrator
description: Orchestrate multiple documentation skills to generate a small repository documentation pack. Use when Codex is asked to implement documentation for a repository as a bundle, create several docs together, assemble onboarding documentation, or delegate README generation plus contributor guidance in one request. Do not use this skill when the user clearly asks for only one documentation artifact; call the specific skill directly instead.
---

# Documentation Orchestrator

Use this skill as a thin wrapper when the user wants more than one documentation artifact generated together.

Keep this skill focused on orchestration. Delegate the actual document creation to specialized skills.

## Delegation Targets

- Use `readme_generator` for repository overview, setup, structure, endpoints, commands, and operational notes.
- Use `contributing_generator` for contributor workflow, quality checks, and pull request guidance.

## Workflow

1. Use this skill only when the user is asking for repository documentation as a bundle, such as "implement documentation for this repository."
2. If the user clearly asks for only one artifact, do not keep this skill active; invoke the specific skill directly instead.
3. If the request includes a repository README, invoke `readme_generator`.
4. If the request includes contributor-facing workflow documentation, invoke `contributing_generator`.
5. Reuse the same repository inspection findings across both outputs so commands and terminology stay consistent.
6. Run `scripts/check_documentation_bundle.py <generated-readme> <generated-contributing>` after drafting both files.
7. Return the generated files together and note any sections that were left intentionally uncertain because the repository does not document them.

## Output Strategy

- Default bundle for a lightweight documentation pack: one generated README and one generated CONTRIBUTING guide.
- Write each document to a new Markdown file instead of replacing existing repository docs.
- Keep the two documents complementary: put product or system overview in the README, and put collaboration and contribution workflow in CONTRIBUTING.

## Quality Bar

- Do not duplicate long sections across both documents.
- Do not invent policies just to make the bundle feel complete.
- Keep the wrapper short; let the delegated skills own the detailed instructions.
