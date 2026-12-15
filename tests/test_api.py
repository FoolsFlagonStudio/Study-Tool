import os

os.environ["STUDYTOOL_DB"] = ":memory:"

from fastapi.testclient import TestClient  # noqa: E402

from studytool.content import topics  # noqa: E402
from studytool.core.problem import get_problem  # noqa: E402
from studytool.main import app, history  # noqa: E402

client = TestClient(app)


def test_every_outline_topic_has_a_generator():
    missing = [t for t, info in topics().items() if not info["has_generator"]]
    assert not missing


def test_module_content_served():
    course = client.get("/api/course").json()
    for section in course["sections"]:
        for module in section["modules"]:
            text = client.get(f"/api/modules/{module['id']}/content").text
            assert text.startswith("---") and "# Module" in text
            for topic in module["topics"]:
                assert f"## {topic['heading']}" in text, topic


def test_quiz_check_and_stats_round_trip():
    history.reset()
    quiz = client.get("/api/quiz", params={"topics": "laws-of-exponents,square-roots", "count": 6, "mode": "mc", "seed": 1}).json()
    problems = quiz["problems"]
    assert len(problems) == 6
    for item in problems:
        assert "answer" not in item and item["format"] == "mc" and len(item["choices"]) == 4
        answer = get_problem(item["id"]).spec.answer
        result = client.post("/api/check", json={"problem_id": item["id"], "format": "mc", "response": answer}).json()
        assert result["correct"] and result["explanation"]

    stats = client.get("/api/stats").json()
    assert stats["attempts"] == 6 and stats["accuracy"] == 1


def test_invalid_input_is_not_recorded():
    history.reset()
    item = client.get("/api/quiz", params={"topics": "combining-like-terms", "count": 1, "mode": "input"}).json()["problems"][0]
    result = client.post("/api/check", json={"problem_id": item["id"], "format": "input", "response": "x +* )"}).json()
    assert result["valid"] is False and result["answer"] is None
    assert client.get("/api/stats").json()["attempts"] == 0


def test_unsimplified_answer_gets_feedback():
    problem = get_problem("multiplying-polynomials:3")
    unexpanded = problem.spec.prompt.split("$")[1]  # the product as written, e.g. (x + 1)(...)
    typed = unexpanded.replace("{", "(").replace("}", ")").replace("^", "^").replace("\\", "")
    result = client.post("/api/check", json={"problem_id": problem.id, "format": "input", "response": typed, "record": False}).json()
    assert result["correct"] is False and "Multiply everything out" in result["feedback"], (typed, result)


def test_adaptive_weights_favor_missed_topics():
    from studytool.quiz import topic_weights

    stats = {"a": {"recent_accuracy": 1.0}, "b": {"recent_accuracy": 0.2}}
    weights = topic_weights(["a", "b", "c"], stats)
    assert weights["b"] > weights["c"] > weights["a"]


def test_preview():
    assert client.post("/api/preview", json={"text": "x^(3/4)"}).json()["latex"] == "x^{\\frac{3}{4}}"
    assert client.post("/api/preview", json={"text": "import os"}).json()["error"]


def test_timing_and_sessions():
    history.reset()
    item = client.get("/api/quiz", params={"topics": "square-roots", "count": 1, "mode": "mc"}).json()["problems"][0]
    answer = get_problem(item["id"]).spec.answer
    client.post("/api/check", json={"problem_id": item["id"], "format": "mc", "response": answer, "seconds": 42.5})
    rows = {row["topic"]: row for row in client.get("/api/stats").json()["topics"]}
    assert rows["square-roots"]["avg_seconds"] == 42.5

    exam = {"kind": "exam", "topics": ["square-roots"], "question_count": 20, "answered": 18, "correct": 16,
            "duration_seconds": 3600, "time_limit_seconds": 3600, "timed_out": True}
    assert client.post("/api/sessions", json=exam).status_code == 200
    assert client.post("/api/sessions", json={**exam, "correct": 19}).status_code == 422
    sessions = client.get("/api/sessions", params={"kind": "exam"}).json()["sessions"]
    assert len(sessions) == 1 and sessions[0]["score"] == 0.8 and sessions[0]["timed_out"] is True


def test_old_database_is_migrated(tmp_path):
    import sqlite3

    from studytool.history import History

    path = tmp_path / "old.db"
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE attempts (id INTEGER PRIMARY KEY, problem_id TEXT, topic TEXT, format TEXT, correct INTEGER, created_at TEXT)")
    db.execute("INSERT INTO attempts VALUES (1, 'square-roots:1', 'square-roots', 'mc', 1, '2026-10-31T00:00:00+00:00')")
    db.commit()
    db.close()
    migrated = History(path)
    migrated.record("square-roots:2", "square-roots", "mc", True, 10)
    assert migrated.topic_stats()["square-roots"]["attempts"] == 2


def test_fill_chart_round_trip():
    import json

    quiz = client.get("/api/quiz", params={"topics": "reciprocal-pairs,unit-circle-chart,identity-matching", "count": 12, "seed": 4}).json()
    fills = [p for p in quiz["problems"] if p["format"] == "fill"]
    assert fills
    for item in fills:
        board = item["fill"]
        blanks = sum(cell is None for row in board["rows"] for cell in row)
        assert blanks and board["bank"] and "answer" not in item
        answers = get_problem(item["id"]).spec.fill.answers
        assert len(answers) == blanks
        result = client.post("/api/check", json={"problem_id": item["id"], "format": "fill", "response": json.dumps(answers), "record": False}).json()
        assert result["correct"] and all(result["cells"]) and result["expected"] == answers
        wrong = [None] * blanks
        result = client.post("/api/check", json={"problem_id": item["id"], "format": "fill", "response": json.dumps(wrong), "record": False}).json()
        assert not result["correct"] and not any(result["cells"])
        assert client.post("/api/check", json={"problem_id": item["id"], "format": "mc", "response": "x"}).status_code == 422


def test_undefined_answers():
    from studytool.core.checker import check
    from studytool.core.problem import make_problem

    found = False
    for seed in range(200):
        problem = make_problem("six-trig-functions", seed)
        if isinstance(problem.spec.expected, str):
            found = True
            assert check(problem, "input", "undefined").correct
            assert check(problem, "input", "DNE").correct
            assert not check(problem, "input", "0").correct
        else:
            assert not check(problem, "input", "undefined").correct
    assert found


def test_graph_figures_are_sent():
    quiz = client.get("/api/quiz", params={"topics": "sinusoid-from-graph,sinusoid-graph-match,trig-graph-identify,tan-cot-from-graph", "count": 8, "seed": 2}).json()
    with_figures = [p for p in quiz["problems"] if p["figure"]]
    assert with_figures
    for item in with_figures:
        assert item["figure"].count("<svg") >= 1 and "polyline" in item["figure"]
        assert "<script" not in item["figure"]


def test_interval_answers():
    from studytool.core.checker import check
    from studytool.core.problem import make_problem

    for seed in range(40):
        problem = make_problem("sinusoid-range", seed)
        if problem.spec.kind == "numbers":
            lo, hi = problem.spec.expected
            assert check(problem, "input", f"[{lo}, {hi}]").correct
            assert not check(problem, "input", f"[{hi}, {lo}]").correct
            return
    raise AssertionError("no range problem generated")


def test_files_are_read_as_utf8():
    """Windows defaults to cp1252, which garbles → × ² in the notes. Always name the encoding."""
    import re
    from pathlib import Path

    for path in Path("studytool").rglob("*.py"):
        for line in path.read_text(encoding="utf-8").splitlines():
            if re.search(r"read_text\(|write_text\(|\bopen\(", line):
                assert "encoding=" in line or "Path(" in line and "read_text" not in line, f"{path}: {line.strip()}"
    notes = client.get("/api/modules/s1m1/content").text
    assert "→" in notes and "â†" not in notes


def test_daily_rotation_reaches_every_topic():
    import random

    from studytool.quiz import rotation_topics

    topic_ids = [f"t{i}" for i in range(20)]
    # Everything seen except t18 and t19; t0 is weakest and was seen most recently.
    stats = {t: {"recent_accuracy": 1.0, "last_seen": f"2026-12-{i + 1:02d}"} for i, t in enumerate(topic_ids[:18])}
    stats["t0"] = {"recent_accuracy": 0.0, "last_seen": "2026-12-30"}

    picks = rotation_topics(topic_ids, 5, stats, random.Random(1))
    assert len(picks) == 5 and len(set(picks)) == 5
    assert {"t18", "t19", "t1"} <= set(picks)  # never-seen first, then the stalest

    # Simulate daily reviews: every topic should come up within a few weeks.
    seen_any = set()
    for day in range(10):
        for t in rotation_topics(topic_ids, 5, stats, random.Random(day)):
            seen_any.add(t)
            stats[t] = {"recent_accuracy": stats.get(t, {}).get("recent_accuracy", 1.0), "last_seen": f"2027-01-{day + 1:02d}"}
    assert seen_any == set(topic_ids)


def test_rotate_param_on_quiz():
    history.reset()
    quiz = client.get("/api/quiz", params={"topics": "laws-of-exponents,square-roots,classifying-polynomials", "count": 3, "rotate": True, "adaptive": True, "seed": 2}).json()
    assert sorted(p["topic"] for p in quiz["problems"]) == ["classifying-polynomials", "laws-of-exponents", "square-roots"]


def test_exam_mix_matches_the_practice_exams():
    from studytool.content import topics as outline

    covered = [t for t, info in outline().items() if info["module"] in ("s1m1", "s1m2", "s1m3", "s1m4")]
    applied = {t for t, info in outline().items() if info.get("applied")}
    quiz = client.get("/api/quiz", params={"topics": ",".join(covered), "count": 30, "exam": True, "seed": 3}).json()["problems"]
    assert len(quiz) == 30
    assert all(p["format"] in ("mc", "input") for p in quiz)  # no chart-filling on an exam
    assert sum(p["format"] == "mc" for p in quiz) >= 18
    stories = sum(p["topic"] in applied for p in quiz)
    assert 17 <= stories <= 23, stories  # about two thirds
