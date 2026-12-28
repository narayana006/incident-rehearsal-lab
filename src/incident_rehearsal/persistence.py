"""Opt-in, versioned JSON checkpoints. Local files are not tamperproof records."""
import json
import os
from pathlib import Path
import tempfile

from .engine import RehearsalError, Session

MAX_CHECKPOINT = 2_000_000


def save_session(session: Session, path: Path) -> None:
    data = json.dumps(session.checkpoint(), indent=2).encode("utf-8")
    if len(data) > MAX_CHECKPOINT:
        raise RehearsalError("Checkpoint exceeds the supported size")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".rehearsal-", delete=False) as stream:
            temporary = Path(stream.name)
            os.chmod(temporary, 0o600)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def load_session(path: Path) -> Session:
    with path.open("rb") as stream:
        data = stream.read(MAX_CHECKPOINT + 1)
    if len(data) > MAX_CHECKPOINT:
        raise RehearsalError("Checkpoint exceeds the supported size")
    try:
        return Session.restore(json.loads(data))
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise RehearsalError("Invalid JSON checkpoint") from exc
