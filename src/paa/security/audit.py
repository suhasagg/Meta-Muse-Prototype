import hashlib, json, time
from pathlib import Path
from threading import Lock

class AuditLog:
    """Append-only hash-chained JSONL audit log for demo/local deployment."""
    def __init__(self, path: str = "/tmp/paa-audit.jsonl"):
        self.path = Path(path)
        self.lock = Lock()
        self.prev = "GENESIS"

    def append(self, event: dict) -> str:
        with self.lock:
            body = {"ts": time.time(), "prev": self.prev, **event}
            digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
            body["hash"] = digest
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a") as f:
                f.write(json.dumps(body) + "\n")
            self.prev = digest
            return digest
