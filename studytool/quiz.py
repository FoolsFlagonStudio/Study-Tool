"""Building quizzes: picking topics, seeds and answer formats."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from .core.problem import REGISTRY, Problem, make_problem

MODES = ("mixed", "mc", "input")
NEW_TOPIC_WEIGHT = 2.5
ROTATION_SHARE = 0.6  # share of a daily review spent on the topics you've gone longest without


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
) -> list[QuizItem]:
    rng = rng or random.Random()
    topic_ids = [t for t in topic_ids if t in REGISTRY]
    if not topic_ids:
        return []
    items, seen = [], set()
    for topic in picks or choose_topics(topic_ids, count, rng, weights):
        for _ in range(5):  # avoid repeating the exact same problem in one quiz
            problem = make_problem(topic, rng.randrange(10**9))
            if problem.spec.prompt not in seen:
                break
        seen.add(problem.spec.prompt)
        items.append(QuizItem(problem, choose_format(problem, mode, rng)))
    return items
