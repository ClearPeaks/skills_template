# AGENTS.md

## Python Execution

When running Python scripts for this repository, always use the repository-managed environment instead of a global `python` or `python.exe` from `PATH`.

Do not assume the user's global Python installation is available, correctly configured, or resolves to the interpreter intended for this repository.

## Preferred Workflow For `uv` Repositories

If the repository is managed with `uv`, prefer:

```powershell
$env:UV_CACHE_DIR='.uv-cache'
uv run python <script> [args...]
```

Notes:

- `.uv-cache` is a suggested local cache directory for sandboxed or restricted environments.
- The cache directory name may vary by repository or environment, so check the repo conventions before assuming the name.
- If `uv run` fails because of a cache-path issue, try pointing `UV_CACHE_DIR` to a writable local directory in the repository.

## Fallback Workflow For Virtual Environments

If the repository uses a local virtual environment, run the repository interpreter directly:

```powershell
.\.venv\Scripts\python.exe <script> [args...]
```

Notes:

- `.venv` is the normal convention for a project-local virtual environment, but it is not guaranteed.
- Check the repository before assuming the virtual environment directory is named `.venv`.
- Do not use bare `python` unless you have verified it resolves to the intended interpreter for the repository.

## Practical Rule

If a skill contains scripts that need to be run, it is required to use the environment intended for the repository.

Order of preference:

1. Use the repository's declared environment manager, such as `uv run`.
2. If needed, use the repository's local virtual environment interpreter directly.
3. Use bare `python` only after verifying that it resolves to the correct interpreter for the repository.
