"""Teste de conexão com o banco de produção, com erro legível e sem nunca imprimir a URL.

Uso (dentro de ingest/, com DATABASE_URL):  uv run python -m jobs.banco
"""

from __future__ import annotations

import sys

import psycopg

from comum.db import conectar


def main() -> int:
    try:
        with conectar() as conn, conn.cursor() as cur:
            cur.execute("SELECT 1")
            cur.fetchone()
    except RuntimeError as erro:
        print(f"::error::{erro}")
        return 1
    except psycopg.Error as erro:
        print(f"::error::Não consegui conectar ao banco ({type(erro).__name__}): {str(erro)[:300]}")
        return 1
    print("Banco acessível.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
