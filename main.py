import os

import psycopg
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello from Adios FastAPI"}


@app.get("/healthz")
def health():
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise HTTPException(503, "Database unavailable")
    try:
        with psycopg.connect(url, connect_timeout=3) as connection:
            connection.execute("SELECT 1").fetchone()
    except psycopg.Error:
        raise HTTPException(503, "Database unavailable") from None
    return {"status": "ok"}


@app.get("/api/config")
def config():
    return {"database_configured": bool(os.environ.get("DATABASE_URL"))}
