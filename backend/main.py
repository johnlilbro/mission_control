from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="Mission Control")
app.mount("/assets", StaticFiles(directory=str(FRONTEND_DIR / "assets")), name="assets")


@app.get("/api/status")
def status():
    return {
        "projects": [
            {
                "name": "lilbro_researcher",
                "status": "active",
                "summary": "Research repo + FastAPI app for summary transformation, idea generation, usage tracking, and Railway prep.",
                "highlights": [
                    "dynamic UI research",
                    "digital twin research",
                    "personalization ideas",
                    "FastAPI prototype app",
                    "SQLite persistence",
                    "Railway deployment prep",
                ],
            },
            {
                "name": "AI_news",
                "status": "active",
                "summary": "Automated AI news puller for Anthropic, OpenAI, and Dell with timestamped markdown outputs and notification-ready completion files.",
                "highlights": [
                    "3 topic agents",
                    "coordinator script",
                    "cron template",
                    "markdown outputs",
                    "notification-ready notes",
                ],
            },
            {
                "name": "mission_control",
                "status": "active",
                "summary": "Meta-dashboard to track the systems, research threads, and apps we are building.",
                "highlights": [
                    "FastAPI backend",
                    "React-style frontend",
                    "project overview dashboard",
                ],
            },
        ],
        "focusAreas": [
            "OpenClaw exploration",
            "AI-native business opportunities",
            "24/7 automation systems",
            "research-to-product workflows",
            "Mission Control visibility",
        ],
        "nextSteps": [
            "Deploy lilbro_researcher prototype",
            "Run AI_news on schedule",
            "Improve persistence and auth",
            "Expand Mission Control into a control surface",
        ],
    }


@app.get("/{full_path:path}")
def frontend(full_path: str = ""):
    return FileResponse(FRONTEND_DIR / "index.html")
