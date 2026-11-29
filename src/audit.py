import time

from src.db import get_connection

_CREATE = """
CREATE TABLE IF NOT EXISTS audit_log (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    thread_id TEXT,
    question TEXT NOT NULL,
    status TEXT,
    best_score DOUBLE PRECISION,
    sources_count INTEGER,
    latency_ms INTEGER
)
"""

_INSERT = """
INSERT INTO audit_log
    (thread_id, question, status, best_score, sources_count, latency_ms)
VALUES (%s, %s, %s, %s, %s, %s)
"""

_table_ready = False


def log_request(thread_id, question, result, started_at):
    """Write one audit row for a finished /ask request.

    Never raises: an audit failure must not break the actual answer.
    """
    global _table_ready
    try:
        latency_ms = int((time.time() - started_at) * 1000)
        with get_connection() as conn:
            with conn.cursor() as cur:
                if not _table_ready:
                    cur.execute(_CREATE)
                    _table_ready = True
                cur.execute(
                    _INSERT,
                    (
                        thread_id,
                        question,
                        result.get("status"),
                        result.get("best_score"),
                        len(result.get("sources") or []),
                        latency_ms,
                    ),
                )
            conn.commit()
    except Exception:
        pass