"""Build a self-contained workshop page that works from file://."""

import json
from pathlib import Path


ROOT = Path(__file__).parents[1]
SOURCE_PATH = ROOT / "frontend" / "index.html"
DATA_PATH = ROOT / "data" / "tracks.json"
OUTPUT_PATH = ROOT / "frontend" / "index_static.html"
MARKER = "<script>\n    const state = {"


def build_static_html() -> str:
    source = SOURCE_PATH.read_text(encoding="utf-8")
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    serialized = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    injection = f"<script>window.__WORKSHOP_DATA__ = {serialized};</script>\n  {MARKER}"
    if MARKER not in source:
        raise ValueError(f"Static-data marker not found in {SOURCE_PATH}")
    return source.replace(MARKER, injection, 1)


if __name__ == "__main__":
    html = build_static_html()
    OUTPUT_PATH.write_text(html, encoding="utf-8")
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    print(
        json.dumps(
            {
                "output": str(OUTPUT_PATH),
                "bytes": len(html.encode("utf-8")),
                "tracks": len(payload["tracks"]),
                "steps": sum(len(track["steps"]) for track in payload["tracks"]),
            }
        )
    )
