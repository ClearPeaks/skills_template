# Contributing

## Getting Started

Use Python 3.10 for local development, which is the version recommended in the repository README. Install project dependencies with `pip install -r requirements.txt`.

This repository is an Azure Functions app. To work locally, make sure you also have the Azure Functions Core Tools available in your environment if you need to start the function host, plus the Microsoft ODBC Driver for SQL Server noted in the repository README.

Several local workflows depend on Azure and internal resources. The repository documents a PowerShell helper to load Key Vault secrets into your session:

```powershell
python .\auxiliary\environment_vars.py | Invoke-Expression
```

The README also notes that a VPN connection is required to reach the database from a local machine.

## Development Workflow

Create a branch, install dependencies, load the required environment variables, and make changes in the relevant application package or service module. The main Azure Functions entrypoints live in `function_app.py`, with implementation code split across folders such as `innohub_backend/`, `services/`, `metadata_extractor/`, `data_quality/`, `carrusel/`, and `auxiliary/`.

For routine development, use the documented helper and validation commands before opening a pull request:

```powershell
pip install -r requirements.txt
pre-commit install
python .\auxiliary\environment_vars.py | Invoke-Expression
pre-commit run -a
pytest
```

If you need to regenerate locked Python dependencies after editing `requirements.in`, the repository shows that `requirements.txt` is produced with `pip-compile`.

## Quality Checks

Run `pre-commit run -a` to execute the configured repository checks across all files. The current pre-commit configuration includes:

- trailing whitespace and end-of-file fixes
- large file and YAML validation
- `requirements-txt-fixer`
- `isort`
- `flake8`
- `bandit -c .bandit.yml`

Run `pytest` to execute the test suite. The repository config enables coverage output with `--cov=. --cov-config=.coveragerc --no-cov-on-fail`.

## Pull Requests

A push to the `main` branch triggers the GitHub Actions deployment workflow for the Azure Function App. Beyond that deployment signal, pull request requirements, reviewer expectations, branch naming rules, and commit message conventions are not clearly documented in the repository.

Before opening a pull request, it is reasonable to ensure that local checks pass and that your change does not break the Azure Functions deployment path used by the repository.

## Notes For Contributors

The local setup is environment-sensitive. Access to Azure Key Vault, the SQL database, and any internal resources may depend on your identity, local Azure authentication state, VPN connectivity, and installed drivers.

The repository includes both synchronous HTTP-triggered functions and a Durable Functions workflow. Be careful when changing `function_app.py`, `host.json`, or integration code that affects Azure bindings and orchestration behavior.

Testing coverage in the repository appears limited to a small `tests/` suite, so changes in integration-heavy areas may require extra manual validation.
