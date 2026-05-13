# from __future__ import annotations

# import logging
# from contextlib import contextmanager
# from pathlib import Path
# import jaydebeapi
# from app.db.pool import OpenEdgePool

# from app.settings import settings

# logger = logging.getLogger(__name__)


# def _validate_jar() -> str:
#     jar_path = Path(settings.openedge_jar_path).resolve()
#     if not jar_path.exists():
#         raise FileNotFoundError(f"openedge.jar not found at: {jar_path}")
#     return str(jar_path)


# @contextmanager
# def openedge_connection():
#     """
#     Context manager for OpenEdge JDBC connection via jaydebeapi.

#     Ensures connections are always closed, even if an exception occurs.
#     """
#     jar_path = _validate_jar()
#     conn = None
#     try:
#         conn = jaydebeapi.connect(
#             settings.jdbc_driver,
#             settings.jdbc_url,
#             [settings.openedge_user, settings.openedge_password],
#             jar_path,
#         )
#         yield conn
#     finally:
#         try:
#             if conn is not None:
#                 conn.close()
#         except Exception:
#             logger.exception("Failed to close OpenEdge connection cleanly")

# from __future__ import annotations

# import logging
# import time
# from contextlib import contextmanager
# from pathlib import Path

# import jaydebeapi

# from app.settings import settings
# from app.db.pool import OpenEdgePool

# logger = logging.getLogger(__name__)

# BROKER_ERR = "OE Broker fails to find a server available"

# # module-level circuit breaker (per process)
# _circuit_open_until = 0.0

# def _configure_fast_read(conn) -> None:
#     """
#     Best-effort 'NO-LOCK-like' session settings for OpenEdge over JDBC:
#       - read-only
#       - autocommit
#       - READ_UNCOMMITTED isolation (dirty reads)
#     Works when jaydebeapi returns a JPype-backed JDBC connection.
#     """
#     # jaydebeapi connection often exposes the underlying JDBC connection as .jconn
#     jconn = getattr(conn, "jconn", None)
#     if jconn is None:
#         # Some environments may not expose it; fail silently (query still works).
#         logger.warning("OpenEdge conn has no .jconn; cannot set read-only/isolation/autocommit")
#         return

#     try:
#         # 1 = java.sql.Connection.TRANSACTION_READ_UNCOMMITTED
#         jconn.setTransactionIsolation(1)
#     except Exception:
#         logger.exception("Failed to set TRANSACTION_READ_UNCOMMITTED on OpenEdge connection")

#     try:
#         jconn.setReadOnly(True)
#     except Exception:
#         logger.exception("Failed to set readOnly=True on OpenEdge connection")

#     try:
#         jconn.setAutoCommit(True)
#     except Exception:
#         logger.exception("Failed to set autoCommit=True on OpenEdge connection")



# def _validate_jar() -> str:
#     jar_path = Path(settings.openedge_jar_path).resolve()
#     if not jar_path.exists():
#         raise FileNotFoundError(f"openedge.jar not found at: {jar_path}")
#     return str(jar_path)


# def _connect_openedge():
#     """
#     Create a NEW OpenEdge JDBC connection.
#     Retries only for broker-capacity errors + opens a circuit breaker to avoid hammering.
#     """
#     global _circuit_open_until

#     now = time.time()
#     if now < _circuit_open_until:
#         raise RuntimeError(
#             f"OpenEdge temporarily unavailable (circuit open until {time.ctime(_circuit_open_until)})."
#         )

#     jar_path = _validate_jar()

#     attempts = int(getattr(settings, "openedge_connect_attempts", 5))
#     base_sleep = float(getattr(settings, "openedge_connect_base_sleep", 0.5))
#     circuit_seconds = int(getattr(settings, "openedge_circuit_seconds", 60))

#     last_err = None
#     for attempt in range(1, attempts + 1):
#         try:
#             return jaydebeapi.connect(
#                 settings.jdbc_driver,
#                 settings.jdbc_url,
#                 [settings.openedge_user, settings.openedge_password],
#                 jar_path,
#             )
#         except Exception as e:
#             last_err = e
#             msg = str(e)

#             if BROKER_ERR in msg:
#                 sleep_s = base_sleep * (2 ** (attempt - 1))
#                 logger.warning(
#                     "OpenEdge broker unavailable (attempt %s/%s). Sleeping %.2fs",
#                     attempt,
#                     attempts,
#                     sleep_s,
#                 )
#                 time.sleep(sleep_s)
#                 continue

#             # Non-broker errors should surface immediately (bad creds, bad URL, jar missing, etc.)
#             raise

#     # Open circuit to avoid constant retries from many requests
#     _circuit_open_until = time.time() + circuit_seconds
#     logger.error(
#         "OpenEdge broker unavailable after %s attempts; opening circuit for %ss. Last error: %s",
#         attempts,
#         circuit_seconds,
#         last_err,
#     )
#     raise last_err


# POOL = OpenEdgePool(
#     connect_fn=_connect_openedge,
#     max_size=int(getattr(settings, "openedge_pool_size", 10)),
# )


# @contextmanager
# def openedge_connection():
#     conn = None
#     try:
#         logger.debug("Acquiring OpenEdge connection...")
#         conn = POOL.acquire(timeout=10)
#         logger.debug("Acquired OpenEdge connection %r", conn)
#         # _configure_fast_read(conn)
#         yield conn
#     except Exception:
#         # Discard connection if it's bad (or partially opened)
#         logger.exception("Error while using OpenEdge connection; discarding")
#         if conn is not None:
#             POOL.discard(conn)
#             conn = None
#         raise
#     finally:
#         if conn is not None:
#             logger.debug("Releasing OpenEdge connection %r", conn)
#             POOL.release(conn)


# ----------------------------------------------------


from __future__ import annotations

import logging
import time
from contextlib import contextmanager
from pathlib import Path

import jaydebeapi

from app.settings import settings
from app.db.pool import OpenEdgePool

logger = logging.getLogger(__name__)

BROKER_ERR = "OE Broker fails to find a server available"

# module-level circuit breaker (per process)
_circuit_open_until = 0.0


def is_transient_openedge_connection_error(exc: Exception) -> bool:
    msg = str(exc).lower()

    transient_patterns = [
        "connection reset by peer",
        "socket write error",
        "socket read error",
        "broken pipe",
        "connection timed out",
        "connection refused",
        "nontransientconnectionexception",
        "communications link failure",
        "oe broker fails to find a server available",
    ]

    return any(pattern in msg for pattern in transient_patterns)

def _validate_jar() -> str:
    jar_path = Path(settings.openedge_jar_path).resolve()
    if not jar_path.exists():
        raise FileNotFoundError(f"openedge.jar not found at: {jar_path}")
    return str(jar_path)


def _configure_fast_read(conn) -> None:
    """
    Best-effort "fast read" session settings for OpenEdge over JDBC.

    Goal:
      - reduce transaction overhead for read-heavy/reporting queries
      - avoid long-lived transactions
      - allow non-blocking reads when acceptable (READ_UNCOMMITTED)

    Notes:
      - Requires jaydebeapi to expose the underlying JDBC connection as `conn.jconn`.
      - Some environments may not expose `.jconn`; in that case we no-op.
      - We mark the connection once configured to avoid repeating it per request.
    """
    if getattr(conn, "_fast_read_configured", False):
        return

    jconn = getattr(conn, "jconn", None)
    if jconn is None:
        logger.warning("OpenEdge conn has no .jconn; cannot set read-only/isolation/autocommit")
        setattr(conn, "_fast_read_configured", True)
        return

   
    try:
        # Autocommit prevents leaving transactions open across requests
        jconn.setAutoCommit(True)
    except Exception:
        logger.exception("Failed to set autoCommit=True on OpenEdge connection")
    
     # Set READ_UNCOMMITTED (1) if supported. This is the closest to "NO-LOCK-like" reads.
    # If your reporting MUST be fully consistent, change this to READ_COMMITTED (2).
    
    try:
        # 1 = java.sql.Connection.TRANSACTION_READ_UNCOMMITTED
        jconn.setTransactionIsolation(1)
    except Exception:
        logger.exception("Failed to set TRANSACTION_READ_UNCOMMITTED on OpenEdge connection")

    try:
        jconn.setReadOnly(True)
    except Exception:
        logger.exception("Failed to set readOnly=True on OpenEdge connection")


    setattr(conn, "_fast_read_configured", True)


def _connect_openedge():
    """
    Create a NEW OpenEdge JDBC connection.
    Retries only for broker-capacity errors + opens a circuit breaker to avoid hammering.
    """
    global _circuit_open_until

    now = time.time()
    if now < _circuit_open_until:
        raise RuntimeError(
            f"OpenEdge temporarily unavailable (circuit open until {time.ctime(_circuit_open_until)})."
        )

    jar_path = _validate_jar()

    attempts = int(getattr(settings, "openedge_connect_attempts", 5))
    base_sleep = float(getattr(settings, "openedge_connect_base_sleep", 0.5))
    circuit_seconds = int(getattr(settings, "openedge_circuit_seconds", 60))

    last_err = None
    for attempt in range(1, attempts + 1):
        try:
            conn = jaydebeapi.connect(
                settings.jdbc_driver,
                settings.jdbc_url,
                [settings.openedge_user, settings.openedge_password],
                jar_path,
            )
            # Configure once at creation time (kept for the life of the pooled connection)
            _configure_fast_read(conn)
            return conn
        except Exception as e:
            last_err = e
            msg = str(e)

            if BROKER_ERR in msg:
                sleep_s = base_sleep * (2 ** (attempt - 1))
                logger.warning(
                    "OpenEdge broker unavailable (attempt %s/%s). Sleeping %.2fs",
                    attempt,
                    attempts,
                    sleep_s,
                )
                time.sleep(sleep_s)
                continue

            # Non-broker errors should surface immediately (bad creds, bad URL, jar missing, etc.)
            raise

    # Open circuit to avoid constant retries from many requests
    _circuit_open_until = time.time() + circuit_seconds
    logger.error(
        "OpenEdge broker unavailable after %s attempts; opening circuit for %ss. Last error: %s",
        attempts,
        circuit_seconds,
        last_err,
    )
    raise last_err


POOL = OpenEdgePool(
    connect_fn=_connect_openedge,
    # IMPORTANT: default pool size should not be 1 for an API. Override in settings as needed.
    max_size=int(getattr(settings, "openedge_pool_size", 5)),
)


@contextmanager
def openedge_connection():
    """
    Acquire a pooled OpenEdge connection for the duration of a request.

    - Connections are created by `_connect_openedge()` and are configured once for fast reads.
    - If an error occurs while using the connection, we discard it from the pool.
    """
    conn = None
    try:
        logger.debug("Acquiring OpenEdge connection...")
        conn = POOL.acquire(timeout=10)
        logger.debug("Acquired OpenEdge connection %r", conn)

        # Safety: if a connection somehow entered the pool before configuration, configure now.
        _configure_fast_read(conn)

        yield conn
    except Exception:
        logger.exception("Error while using OpenEdge connection; discarding")
        if conn is not None:
            POOL.discard(conn)
            conn = None
        raise
    finally:
        if conn is not None:
            logger.debug("Releasing OpenEdge connection %r", conn)
            POOL.release(conn)

