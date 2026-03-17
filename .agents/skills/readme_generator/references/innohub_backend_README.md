# InnoHub Backend

Azure Functions backend that extracts SharePoint metadata, generates AI summaries/tags/vectors, indexes content in Azure AI Search, and computes data-quality metrics for InnoHub.

## Overview

- Syncs SharePoint documents into SQL metadata tables.
- Generates summaries, technology/domain/industry/functional tags, and embeddings with Azure OpenAI.
- Keeps Azure AI Search in sync with new, updated, and deleted documents.
- Computes data-quality issues, metrics, and KPI tables.
- Generates monthly carousel images for new content.

## Main Workflows

1. Metadata extraction (`metadata_extractor/`) populates `W_INNOHUB_METADATA_CONTENT_F`.
2. Indexing pipeline (`innohub_backend/main.py`) reads documents, generates AI metadata, updates AI Search, and updates control table records.
3. Regeneration workflows refresh summaries or tags for already indexed records.
4. Data quality workflows populate quality issue, metric, and KPI tables.
5. Carousel workflow creates and uploads presentation images to SharePoint.

## Endpoints

When running locally with Azure Functions Core Tools, routes are exposed under `/api/*` by default.

| Route | Method | Purpose |
|---|---|---|
| `/api/innohub_backend_http` | `GET`, `POST` | Main indexing pipeline. Optional body: `{"docs": ["file_id_1", "file_id_2"]}` |
| `/api/summaries_regeneration` | `GET` | Regenerate summaries and vectors for indexed documents |
| `/api/tags_regeneration` | `GET` | Regenerate tags for indexed documents |
| `/api/data_quality_files_http` | `GET` | Compute row-level data quality issues |
| `/api/data_quality_metrics_http` | `GET` | Compute aggregated data quality metrics |
| `/api/data_quality_kpis_http` | `GET` | Compute KPI layer from quality metrics |
| `/api/innohub_carrusel_http` | `GET` | Generate and upload monthly carousel images |
| `/api/start_metadata_extraction_job` | `GET` | Start durable metadata extraction orchestration |

> [!NOTE]
> Durable Functions hub name is configured as `MetadataExtractorTaskHub` in `host.json`.

## Project Structure

```text
.
|-- function_app.py                # Azure Functions entrypoints
|-- innohub_backend/               # Indexing + summary/tag regeneration logic
|-- metadata_extractor/            # SharePoint metadata extraction pipeline
|-- services/                      # Integrations (OpenAI, AI Search, SharePoint, Blob)
|-- common/                        # Key Vault client, DB session, ORM models
|-- data_quality/                  # Data quality files/metrics/KPI processing
|-- carrusel/                      # Carousel image generation
|-- auxiliary/                     # Helper scripts (env vars, metadata tools)
`-- tests/                         # Unit tests
```

## Prerequisites

- Python `3.10`
- ODBC Driver `18` for SQL Server
- Azure Functions Core Tools `v4`
- Access to Azure resources (Key Vault, SQL, AI Search, OpenAI, SharePoint)
- Network/VPN access to reach the SQL environment

## Local Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Load secrets from Key Vault into environment variables:

```powershell
python .\auxiliary\environment_vars.py | Invoke-Expression
```

3. Run the function app:

```bash
func start
```

## Required Secrets / Environment Variables

The app resolves secrets through `common/keyvault.py` (which maps underscores to dashes for Key Vault lookup). Typical required values include:

- `SP_HOSTNAME`
- `SP_SITE_NAME`
- `SP_DELEGATED_APP_ID`
- `SP_DELEGATED_APP_SECRET`
- `SP_TENANT_ID`
- `SQL_SERVER`
- `SQL_DATABASE`
- `SQL_APP_ID`
- `SQL_APP_SECRET`
- `AZURE_SEARCH_SERVICE_ENDPOINT`
- `AZURE_SEARCH_INDEX_NAME_V3`
- `AZURE_SEARCH_API_KEY`
- `AZURE_OPENAI_API_KEY`
- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_GPT_DEPLOYMENT_ID`
- `AZURE_OPENAI_EMBEDDING_DEPLOYMENT_ID`
- `AZURE_COGNITIVE_SERVICES_API_KEY`
- `AZURE_COGNITIVE_SERVICES_ENDPOINT`
- `STORAGE_ACCOUNT_NAME`
- `STORAGE_ACCOUNT_KEY`
- `METADATA_EXTRACTOR_LOGS_CONTAINER_NAME`

## Development Commands

Run tests:

```bash
pytest
```

Enable and run quality checks:

```bash
pre-commit install
pre-commit run -a
```

## Operational Notes

> [!IMPORTANT]
> `common/database/session.py` initializes DB connection parameters at import time from Key Vault. Missing secrets will break startup paths that import DB modules.

> [!TIP]
> The metadata extractor truncates and repopulates the metadata content table, then uploads extractor logs to Blob Storage. Run it only with correct credentials and target environment.

