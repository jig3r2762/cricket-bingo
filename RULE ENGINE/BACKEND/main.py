import sys
import os
import uuid
from typing import Optional

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from game_service import GameService

app = FastAPI(title="Cricket Bingo API")

# CORS Configuration - Production ready
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://localhost:8080",
    "http://localhost:8081",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:8080",
    "http://127.0.0.1:8081",
    "http://192.168.1.9:8080",
    "http://192.168.1.9:8081",
]

# Add production origins from environment variable if set
PRODUCTION_ORIGIN = os.getenv("FRONTEND_ORIGIN")
if PRODUCTION_ORIGIN:
    for origin in PRODUCTION_ORIGIN.split(","):
        ALLOWED_ORIGINS.append(origin.strip())

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Content-Type", "X-Session-ID"],
)

# Session-based game storage
game_sessions: dict[str, GameService] = {}


class GuessRequest(BaseModel):
    row: int = Field(..., ge=0, le=3, description="Row index (0-3)")
    col: int = Field(..., ge=0, le=3, description="Column index (0-3)")


def validate_session(session_id: Optional[str]) -> tuple[str, GameService]:
    """Validate session exists, raise error if not."""
    if not session_id or session_id not in game_sessions:
        raise HTTPException(
            status_code=400,
            detail="Invalid or missing session. Call /game/start first."
        )
    return session_id, game_sessions[session_id]


@app.get("/")
def root():
    return {"status": "Cricket Bingo API running"}


@app.post("/game/start")
def start_game():
    """Start a new game and return session ID."""
    session_id = str(uuid.uuid4())
    game_service = GameService()
    game_sessions[session_id] = game_service

    state = game_service.start_game()
    state["session_id"] = session_id
    return state


@app.post("/game/next")
def next_player(x_session_id: Optional[str] = Header(None, alias="X-Session-ID")):
    """Advance to next player."""
    session_id, game_service = validate_session(x_session_id)
    state = game_service.next_player()
    state["session_id"] = session_id
    return state


@app.post("/game/guess")
def guess(
    payload: GuessRequest,
    x_session_id: Optional[str] = Header(None, alias="X-Session-ID")
):
    """Make a guess on a cell."""
    session_id, game_service = validate_session(x_session_id)
    state = game_service.guess(payload.row, payload.col)
    state["session_id"] = session_id
    return state


@app.post("/game/wildcard")
def wildcard(x_session_id: Optional[str] = Header(None, alias="X-Session-ID")):
    """Use a wildcard to mark a random cell."""
    session_id, game_service = validate_session(x_session_id)
    state = game_service.use_wildcard()
    state["session_id"] = session_id
    return state


@app.get("/game/state")
def get_state(x_session_id: Optional[str] = Header(None, alias="X-Session-ID")):
    """Get current game state."""
    session_id, game_service = validate_session(x_session_id)
    state = game_service.get_state()
    state["session_id"] = session_id
    return state


@app.delete("/game/end")
def end_game(x_session_id: Optional[str] = Header(None, alias="X-Session-ID")):
    """End and cleanup a game session."""
    if x_session_id and x_session_id in game_sessions:
        del game_sessions[x_session_id]
        return {"status": "Game session ended", "session_id": x_session_id}
    raise HTTPException(status_code=404, detail="Session not found")

