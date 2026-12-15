"""Building quizzes: picking topics, seeds and answer formats."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from .core.problem import REGISTRY, Problem, make_problem

MODES = ("mixed", "mc", "input")
NEW_TOPIC_WEIGHT = 2.5
ROTATION_SHARE = 0.6  # share of a daily review spent on the topics you've gone longest without
EXAM_APPLIED_SHARE = 2 / 3  # the practice exams ask about two thirds of their questions as stories, tables or graphs
EXAM_TYPED_SHARE = 0.2  # proctored exams mix in some typed answers; the rest are multiple choice


@dataclass
class QuizItem:
    problem: Problem
    format: str


def topic_weights(topic_ids: list[str], stats: dict[str, dict]) -> dict[str, float]:
    """Adaptive weighting: topics you miss come up more, new topics get a boost,
    and topics you've mastered still appear now and then so they don't fade."""
    weights = {}
    for topic in topic_ids:
        entry = stats.get(topic)
        if not entry:
            weights[topic] = NEW_TOPIC_WEIGHT
        else:
            weights[topic] = 1 + 3 * (1 - entry["recent_accuracy"])
    return weights


def choose_topics(topic_ids: list[str], count: int, rng: random.Random, weights: dict[str, float] | None) -> list[str]:
    if weights:
        picks = rng.choices(topic_ids, weights=[weights[t] for t in topic_ids], k=count)
    else:
        picks = []
        while len(picks) < count:
            batch = list(topic_ids)
            rng.shuffle(batch)
            picks.extend(batch)
        picks = picks[:count]
    return picks


def weighted_sample(topic_ids: list[str], weights: dict[str, float], k: int, rng: random.Random) -> list[str]:
    """Pick up to k distinct topics, favoring higher weights."""
    keyed = sorted(topic_ids, key=lambda t: rng.random() ** (1 / weights[t]), reverse=True)
    return keyed[:k]


def rotation_topics(topic_ids: list[str], count: int, stats: dict[str, dict], rng: random.Random) -> list[str]:
    """Daily review: most slots go to the topics you've gone longest without seeing
    (never-seen ones first, in course order), so every covered topic comes around
    in turn. The rest lean toward weak spots, without repeating a topic."""
    never = [t for t in topic_ids if t not in stats]
    seen = [t for t in topic_ids if t in stats]
    rng.shuffle(seen)  # random order among ties
    seen.sort(key=lambda t: stats[t].get("last_seen") or "")
    rotation = (never + seen)[: math.ceil(count * ROTATION_SHARE)]

    rest = [t for t in topic_ids if t not in rotation]
    picks = rotation + weighted_sample(rest, topic_weights(rest, stats), count - len(rotation), rng)
    while len(picks) < count:  # more questions than topics: go around again
        picks += weighted_sample(topic_ids, topic_weights(topic_ids, stats), count - len(picks), rng)
    rng.shuffle(picks)
    return picks


def cycle(pool: list[str], k: int, rng: random.Random) -> list[str]:
    """k topics from pool, using every topic once before any repeats."""
    out: list[str] = []
    while len(out) < k and pool:
        batch = list(pool)
        rng.shuffle(batch)
        out.extend(batch)
    return out[:k]


@lru_cache(maxsize=None)
def chart_only(topic: str) -> bool:
    """Topics that only ever make fill-in charts - the real exams don't have those."""
    return all(make_problem(topic, seed).formats() == ["fill"] for seed in range(8))


def exam_topics(topic_ids: list[str], count: int, applied: set[str], rng: random.Random) -> list[str]:
    """Exam mix: about two thirds from story/table/graph topics, the rest from
    the plain skills, spread across as many topics as possible."""
    topic_ids = [t for t in topic_ids if t in REGISTRY and not chart_only(t)]
    stories = [t for t in topic_ids if t in applied]
    plain = [t for t in topic_ids if t not in applied]
    n_story = round(count * EXAM_APPLIED_SHARE) if stories and plain else (count if stories else 0)
    picks = cycle(stories, n_story, rng) + cycle(plain, count - n_story, rng)
    rng.shuffle(picks)
    return picks


def choose_format(problem: Problem, mode: str, rng: random.Random) -> str:
    formats = problem.formats()
    if mode in formats:
        return mode
    return rng.choice(formats)


def build_quiz(
    topic_ids: list[str],
    count: int,
    mode: str = "mixed",
    weights: dict[str, float] | None = None,
    rng: random.Random | None = None,
    picks: list[str] | None = None,
    exam: bool = False,
) -> list[QuizItem]:
    rng = rng or random.Random()
    topic_ids = [t for t in topic_ids if t in REGISTRY]
    if not topic_ids:
        return []
    items, seen = [], set()
    for topic in picks or choose_topics(topic_ids, count, rng, weights):
        for _ in range(8):  # avoid repeats in one quiz; exams also skip chart-filling problems
            problem = make_problem(topic, rng.randrange(10**9))
            if problem.spec.prompt not in seen and not (exam and problem.formats() == ["fill"]):
                break
        if exam and problem.formats() == ["fill"]:
            continue
        seen.add(problem.spec.prompt)
        if exam:
            fmt = "input" if problem.supports_input and (not problem.supports_mc or rng.random() < EXAM_TYPED_SHARE) else "mc"
        else:
            fmt = choose_format(problem, mode, rng)
        items.append(QuizItem(problem, fmt))
    return items
