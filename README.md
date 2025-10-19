# Version Tracking Demo (Tableau + Snowflake + SQL Server)

This repo is a **demo** of a practical, unified version-tracking and CI/CD approach for:
- **Tableau** workbooks/datasources (`tableau/`)
- **Snowflake** database objects (`snowflake/`)
- **Microsoft SQL Server** database objects (`sqlserver/`)

It uses **Git + GitHub Actions** with environment-specific deploys (Dev → Test → Prod).

## Quick Start

1) Create GitHub environments: `dev`, `test`, `prod` and add secrets (see below).
2) Commit + push to `main`. CI validates and deploys to **Dev**. Tags promote to Test/Prod.

### Required secrets (per env)
Snowflake: `SNOWFLAKE_ACCOUNT`, `SNOWFLAKE_USER`, `SNOWFLAKE_PASSWORD`, `SNOWFLAKE_ROLE`, `SNOWFLAKE_WAREHOUSE`, `SNOWFLAKE_DATABASE`, `SNOWFLAKE_SCHEMA`  
SQL Server: `MSSQL_HOST`, `MSSQL_PORT`, `MSSQL_DATABASE`, `MSSQL_USER`, `MSSQL_PASSWORD`  
Tableau: `TABLEAU_SERVER`, `TABLEAU_SITE`, `TABLEAU_TOKEN_NAME`, `TABLEAU_TOKEN_SECRET`, `TABLEAU_PROJECT`
