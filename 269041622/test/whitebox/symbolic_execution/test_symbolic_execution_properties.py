"""
Student ID: 269041622
Technique:  White-box - Symbolic Execution (Z3)
Targets:    check_price_range, price_in_range (US-4.7), compare_prices (US-4.9)

The real functions are run with symbolic prices. At every branch both answers are
explored, and Z3 removes the paths that no input can reach. The execution trees are
drawn in Docs/Measurement/Symbolic_Execution.md.
"""

import pytest
import z3

from src.properties import Property_manager as pm
from symbolic_values import Tracer, call_symbolically, solve, symbolic_names


def explore(function, arguments):
    """Return (path condition, result, example input) for every reachable path."""
    paths = []
    waiting = [[]]
    while waiting:
        prefix = waiting.pop()
        tracer = Tracer(lambda _, n, p=prefix: p[n] if n < len(p) else True)
        result = call_symbolically(function, arguments, tracer)
        answers = [answer for _, answer in tracer.branches]
        for n in range(len(prefix), len(answers)):
            waiting.append(answers[:n] + [False])
        example = solve(tracer.path_condition(), symbolic_names(arguments))
        if example is not None:
            paths.append((tracer.path_condition(), result, example))
    return paths


def always_true(assumptions, claim):
    """Z3 proves a claim by failing to find any counterexample."""
    solver = z3.Solver()
    solver.add(*assumptions, z3.Not(claim))
    return solver.check() == z3.unsat


# The number of reachable paths was worked out by hand from the source code.
CASES = [
    (pm.check_price_range, [None, None], 1),
    (pm.check_price_range, ["minimum", None], 2),
    (pm.check_price_range, [None, "maximum"], 2),
    (pm.check_price_range, ["minimum", "maximum"], 4),
    (pm.price_in_range, ["price", None, None], 1),
    (pm.price_in_range, ["price", "minimum", None], 2),
    (pm.price_in_range, ["price", None, "maximum"], 2),
    (pm.price_in_range, ["price", "minimum", "maximum"], 3),
    (pm.compare_prices, ["first", "second"], 4),
]


# Student ID: 269041622 | Target: check_price_range, price_in_range, compare_prices
# Technique: Symbolic Execution - solve each path condition, then replay the real function
@pytest.mark.parametrize("function, arguments, path_count", CASES)
def test_every_path_is_reachable_and_replays(function, arguments, path_count):
    paths = explore(function, arguments)
    assert len(paths) == path_count
    for _, result, example in paths:
        concrete = [example[a] if isinstance(a, str) else a for a in arguments]
        assert function(*concrete) == result


# Student ID: 269041622 | Target: price_in_range (US-4.7) | Symbolic Execution
# Proof for all numbers: the result is True exactly when minimum <= price <= maximum
def test_price_in_range_is_correct_for_all_prices():
    price, minimum, maximum = z3.Reals("price minimum maximum")
    inside = z3.And(minimum <= price, price <= maximum)
    for condition, result, _ in explore(pm.price_in_range, ["price", "minimum", "maximum"]):
        assert always_true(condition, inside if result else z3.Not(inside))


# Student ID: 269041622 | Target: check_price_range (US-4.7) | Symbolic Execution
# Proof for all numbers: a range is usable exactly when 0 <= minimum <= maximum
def test_check_price_range_is_correct_for_all_limits():
    minimum, maximum = z3.Reals("minimum maximum")
    usable = z3.And(0 <= minimum, minimum <= maximum)
    for condition, result, _ in explore(pm.check_price_range, ["minimum", "maximum"]):
        assert always_true(condition, usable if result else z3.Not(usable))


# Student ID: 269041622 | Target: compare_prices (US-4.9) | Symbolic Execution
# Proof for all numbers: each answer matches its definition
def test_compare_prices_is_correct_for_all_prices():
    first, second = z3.Reals("first second")
    limit = pm.RENT_SALE_THRESHOLD
    same_kind = (first < limit) == (second < limit)
    meaning = {
        "not comparable": z3.Not(same_kind),
        "first": z3.And(same_kind, first < second),
        "second": z3.And(same_kind, first > second),
        "equal": first == second,
    }
    paths = explore(pm.compare_prices, ["first", "second"])
    assert {result for _, result, _ in paths} == set(meaning)
    for condition, result, _ in paths:
        assert always_true(condition, meaning[result])
