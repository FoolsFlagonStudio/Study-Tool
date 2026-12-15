"""FastAPI app: serves the API and the web frontend.

Run with:  uvicorn studytool.main:app --reload
"""

from __future__ import annotations

import os
import random
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from . import content
from . import generators  # noqa: F401  (registers every generator)
from .core import checker
from .core.problem import Problem, get_problem
from .history import History
from .quiz import MODES, build_quiz, exam_topics, rotation_topics, topic_weights

WEB_DIR = Path(__file__).resolve().parent / "web"

app = FastAPI(title="Study Tool", version="0.1.0", description="Generated practice quizzes with notes, by topic.")
history = History(os.environ.get("STUDYTOOL_DB", "data/history.db"))


# ---------------------------------------------------------------- models


class CheckRequest(BaseModel):
    problem_id: str
    format: str = Field(pattern="^(mc|input|fill)$")
    response: str = Field(max_length=6000)
    record: bool = True
    seconds: float | None = Field(None, ge=0, le=36000, description="Time spent on the question")


class SessionRequest(BaseModel):
    kind: str = Field(pattern="^(exam|daily|custom|review)$")
    topics: list[str] = Field(max_length=100)
    question_count: int = Field(ge=1, le=200)
    answered: int = Field(ge=0, le=200)
    correct: int = Field(ge=0, le=200)
    duration_seconds: float = Field(ge=0, le=36000)
    time_limit_seconds: float | None = Field(None, ge=0, le=36000)
    timed_out: bool = False


class PreviewRequest(BaseModel):
    text: str = Field(max_length=300)


def public_problem(problem: Problem, fmt: str) -> dict:
    """What the browser gets - everything except the answer."""
    topics = content.topics()
    return {
        "id": problem.id,
        "topic": problem.topic,
        "topic_title": topics.get(problem.topic, {}).get("title", problem.topic),
        "module": topics.get(problem.topic, {}).get("module"),
        "format": fmt,
        "formats": problem.formats(),
        "prompt": problem.spec.prompt,
        "choices": problem.choices if fmt == "mc" else [],
        "input_hint": problem.spec.input_hint if fmt == "input" else "",
        "fill": public_fill(problem) if fmt == "fill" else None,
        "figure": problem.spec.figure,
    }


def public_fill(problem: Problem) -> dict:
    fill = problem.spec.fill
    return {
        "headers": fill.headers,
        "rows": fill.rows,
        "bank": problem.bank,
        "reusable": fill.reusable,
        "layout": fill.layout,
        "positions": fill.positions,
    }


# ---------------------------------------------------------------- routes


@app.get("/api/course")
def course():
    return content.load_course()


@app.get("/api/modules/{module_id}/content", response_class=PlainTextResponse)
def module_content(module_id: str):
    try:
        return content.module_markdown(module_id)
    except KeyError:
        raise HTTPException(404, f"Unknown module {module_id!r}") from None


@app.get("/api/quiz")
def quiz(
    topics: str = Query(..., description="Comma-separated topic ids"),
    count: int = Query(10, ge=1, le=100),
    mode: str = Query("mixed"),
    adaptive: bool = False,
    rotate: bool = False,
    exam: bool = False,
    seed: int | None = None,
):
    if mode not in MODES:
        raise HTTPException(422, f"mode must be one of {MODES}")
    topic_ids = [t for t in topics.split(",") if t]
    unknown = [t for t in topic_ids if t not in content.topics()]
    if unknown:
        raise HTTPException(422, f"Unknown topics: {', '.join(unknown)}")
    rng = random.Random(seed)
    stats = history.topic_stats() if adaptive or rotate else {}
    weights = topic_weights(topic_ids, stats) if adaptive else None
    if exam:
        applied = {t for t, info in content.topics().items() if info.get("applied")}
        picks = exam_topics(topic_ids, count, applied, rng)
    else:
        picks = rotation_topics(topic_ids, count, stats, rng) if rotate else None
    items = build_quiz(topic_ids, count, mode, weights, rng, picks, exam=exam)
    return {"problems": [public_problem(item.problem, item.format) for item in items]}


@app.post("/api/check")
def check(req: CheckRequest):
    try:
        problem = get_problem(req.problem_id)
    except (KeyError, ValueError):
        raise HTTPException(404, "Unknown problem") from None
    if req.format not in problem.formats():
        raise HTTPException(422, f"This problem doesn't support {req.format!r} answers")
    result = checker.check(problem, req.format, req.response)
    if result.valid and req.record:
        history.record(problem.id, problem.topic, req.format, result.correct, req.seconds)
    return {
        "correct": result.correct,
        "valid": result.valid,
        "feedback": result.feedback,
        "answer": problem.spec.answer if result.valid else None,
        "explanation": problem.spec.explanation if result.valid else None,
        "cells": result.cells,
        "expected": problem.spec.fill.answers if result.valid and problem.spec.fill else None,
    }


@app.post("/api/preview")
def preview(req: PreviewRequest):
    try:
        return {"latex": checker.preview(req.text), "error": None}
    except checker.InputError as err:
        return {"latex": None, "error": str(err)}


@app.get("/api/stats")
def stats():
    per_topic = history.topic_stats()
    topics = content.topics()
    rows = []
    for topic_id, topic in topics.items():
        entry = per_topic.get(topic_id)
        rows.append({"topic": topic_id, "title": topic["title"], "module": topic["module"], **(entry or {"attempts": 0})})
    attempts = sum(e["attempts"] for e in per_topic.values())
    correct = sum(e["correct"] for e in per_topic.values())
    return {
        "topics": rows,
        "attempts": attempts,
        "accuracy": correct / attempts if attempts else None,
        "days_studied": history.days_studied(),
    }


@app.post("/api/sessions")
def record_session(req: SessionRequest):
    if req.correct > req.answered or req.answered > req.question_count:
        raise HTTPException(422, "correct <= answered <= question_count")
    session_id = history.record_session(**req.model_dump())
    return {"id": session_id}


@app.get("/api/sessions")
def list_sessions(kind: str | None = None, limit: int = Query(30, ge=1, le=200)):
    return {"sessions": history.sessions(kind, limit)}


@app.delete("/api/stats")
def reset_stats():
    history.reset()
    return {"ok": True}


app.mount("/", StaticFiles(directory=WEB_DIR, html=True), name="web")
