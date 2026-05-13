import threading
# import time
import queue
# import jaydebeapi

class OpenEdgePool:
    def __init__(self, *, connect_fn, max_size=5):
        self._connect_fn = connect_fn
        self._max_size = max_size
        self._q = queue.LifoQueue(maxsize=max_size)
        self._created = 0
        self._lock = threading.Lock()

    def _new_conn(self):
        return self._connect_fn()
    
    def _is_alive(self, conn) -> bool:
        try:
            jconn = getattr(conn, "jconn", None)

            if jconn is None:
                return True

            return not jconn.isClosed()

        except Exception:
            return False

    def acquire(self, timeout=10):
        try:
            return self._q.get_nowait()
        except queue.Empty:
            with self._lock:
                if self._created < self._max_size:
                    self._created += 1
                    return self._new_conn()
            # pool at capacity; wait for a returned conn
            return self._q.get(timeout=timeout)
    

    def release(self, conn):
        try:
            self._q.put_nowait(conn)
        except queue.Full:
            # extra connection; close it
            try:
                conn.close()
            except Exception:
                pass
            with self._lock:
                self._created = max(0, self._created - 1)
    def discard(self, conn):
        try:
            conn.close()
        except Exception:
            pass
        with self._lock:
            self._created = max(0, self._created - 1)


    def closeall(self):
        while True:
            try:
                conn = self._q.get_nowait()
            except queue.Empty:
                break
            try:
                conn.close()
            except Exception:
                pass
        with self._lock:
            self._created = 0
