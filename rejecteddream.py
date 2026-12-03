"""An overnight merge is kept only when it was accepted."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['dreamdiff']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import dreamdiff

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, accept_it):
    store = {}
    proposal = dreamdiff.propose([
        {"key": "lease", "text": "March"},
        {"key": "lease", "text": "March"},
    ])
    if accept_it:
        dreamdiff.accept(store, proposal)
    else:
        dreamdiff.reject(store, proposal)
    beliefs = store.get("beliefs") or []
    if not beliefs:
        return _refuse("rejected")
    return _keep(directory, beliefs[0]["texts"][0])
