"""Instruction app for the virtual wallet Genie Code workshop."""

import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles


ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "tracks.json"

with DATA_PATH.open(encoding="utf-8") as workshop_file:
    WORKSHOP_DATA = json.load(workshop_file)

TRACKS_BY_ID = {track["id"]: track for track in WORKSHOP_DATA["tracks"]}

app = FastAPI(title="Genie Code Workshop — Virtual Wallet", version="1.0.0")


@app.get("/api/workshop")
def get_workshop():
    return WORKSHOP_DATA["workshop"]


@app.get("/api/tracks")
def list_tracks():
    return [
        {
            "id": track["id"],
            "title": track["title"],
            "subtitle": track["subtitle"],
            "description": track["description"],
            "icon": track["icon"],
            "color": track["color"],
            "estimatedMinutes": track["estimatedMinutes"],
            "stepCount": len(track["steps"]),
        }
        for track in WORKSHOP_DATA["tracks"]
    ]


@app.get("/api/tracks/{track_id}")
def get_track(track_id: str):
    track = TRACKS_BY_ID.get(track_id)
    if track is None:
        raise HTTPException(status_code=404, detail=f"Track '{track_id}' not found")
    return track


@app.get("/api/prompts.md", response_class=PlainTextResponse)
def export_prompts():
    lines = [
        "# Genie Code Workshop — Virtual Wallet",
        "",
        "Reemplaza los tokens `{{...}}` antes de usar cada prompt.",
        "",
    ]
    for track in WORKSHOP_DATA["tracks"]:
        lines.extend([f"## {track['title']}", ""])
        for step in track["steps"]:
            lines.extend(
                [
                    f"### {step['stepNumber']}. {step['title']}",
                    "",
                    step["prompt"],
                    "",
                    "---",
                    "",
                ]
            )
    return "\n".join(lines)


app.mount("/", StaticFiles(directory=ROOT / "frontend", html=True), name="frontend")

