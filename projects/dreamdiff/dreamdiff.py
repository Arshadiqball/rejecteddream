"""dreamdiff — accept or reject an overnight merge."""
from __future__ import annotations


def propose(episodes: list[dict]) -> dict:
    if not episodes:
        raise ValueError("episodes required")
    grouped: dict[str, list[str]] = {}
    for episode in episodes:
        key = str(episode.get("key", "")).strip()
        text = str(episode.get("text", "")).strip()
        if not key or not text:
            raise ValueError("key and text required")
        grouped.setdefault(key, [])
        if text not in grouped[key]:
            grouped[key].append(text)
    after = [{"key": key, "texts": values} for key, values in sorted(grouped.items())]
    return {"before": list(episodes), "after": after}


def accept(store: dict, proposal: dict) -> None:
    store["beliefs"] = proposal["after"]


def reject(store: dict, proposal: dict) -> None:
    store.setdefault("beliefs", [])
