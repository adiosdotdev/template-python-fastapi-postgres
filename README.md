# FastAPI with PostgreSQL

Adios provisions a private PostgreSQL 16 database. For local development, set `DATABASE_URL` to a disposable PostgreSQL database. The readiness check at `/healthz` runs `SELECT 1`.

Deploy with `adios up`.
