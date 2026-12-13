"""Every generator, over many seeds: the right answer must be accepted (typed and
multiple choice), wrong choices must be rejected, and generation must be
deterministic so a problem can be rebuilt from its id."""

import json

import pytest

import studytool.generators  # noqa: F401  (registers generators)
from studytool.core.checker import check
from studytool.core.problem import REGISTRY, get_problem, make_problem

SEEDS = range(80)


def typed(problem) -> str:
    spec = problem.spec
    if isinstance(spec.expected, str):
        return spec.expected
    if spec.kind == "numbers":
        return ", ".join(str(val) for val in spec.expected)
    return str(spec.expected)


def check_fill(problem):
    fill = problem.spec.fill
    assert sorted(set(fill.answers)) == sorted(set(fill.answers) & set(problem.bank)), problem.id
    if not fill.reusable:
        for tile in set(fill.answers):
            assert problem.bank.count(tile) >= fill.answers.count(tile), problem.id
    right = check(problem, "fill", json.dumps(fill.answers))
    assert right.correct and all(right.cells), problem.id
    wrong_tile = next((t for t in problem.bank if t != fill.answers[0]), None)
    if wrong_tile is not None:
        result = check(problem, "fill", json.dumps([wrong_tile, *fill.answers[1:]]))
        assert not result.correct and result.cells[0] is False and all(result.cells[1:]), problem.id
    assert check(problem, "fill", "not json").valid is False
    assert "|" in problem.spec.answer  # the solved chart, as a markdown table


@pytest.mark.parametrize("topic", sorted(REGISTRY))
def test_generator(topic):
    mc_count = fill_count = 0
    for seed in SEEDS:
        problem = make_problem(topic, seed)
        spec = problem.spec
        assert problem.formats(), f"{problem.id} has no answer format"
        assert spec.prompt and spec.explanation and spec.answer

        if spec.kind == "fill":
            fill_count += 1
            check_fill(problem)

        if problem.supports_mc:
            mc_count += 1
            assert problem.choices.count(spec.answer) == 1, problem.id
            assert len(set(problem.choices)) == len(problem.choices), problem.id
            for choice in problem.choices:
                assert check(problem, "mc", choice).correct == (choice == spec.answer)

        if problem.supports_input:
            result = check(problem, "input", typed(problem))
            assert result.correct, f"{problem.id}: typed {typed(problem)!r} rejected ({result.feedback}) | {spec.prompt}"

        again = make_problem(topic, seed)
        assert (again.spec.prompt, again.choices) == (spec.prompt, problem.choices)
        assert get_problem(problem.id).spec.prompt == spec.prompt

    regular = len(SEEDS) - fill_count
    assert mc_count >= regular // 2, f"{topic}: multiple choice available for only {mc_count} of {regular} seeds"


def test_identity_bank_never_repeats_a_left_side():
    # cot θ = cos θ/sin θ and cot θ = 1/tan θ in one chart can't be told apart, so a swap would be marked wrong.
    for seed in range(300):
        rows = make_problem("identity-matching", seed).spec.fill.rows
        lefts = [row[0] for row in rows]
        assert len(lefts) == len(set(lefts)), (seed, lefts)
