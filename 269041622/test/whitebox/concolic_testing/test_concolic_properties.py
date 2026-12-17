"""
Student ID: 269041622
Technique:  White-box - Concolic Testing (concrete + symbolic, Z3)
Targets:    check_price_range, price_in_range (US-4.7), compare_prices (US-4.9)

1. Run the real function with ordinary numbers and record the branch conditions.
2. Negate one condition, keeping the ones before it, and ask Z3 for a new input.
3. Run again with that input, until no new path is found.
"""

import pytest
import z3

from src.properties import Property_manager as pm
from symbolic_values import Tracer, call_symbolically, solve, symbolic_names


def run_concolic(function, arguments, start):
    """Return {path: (inputs, result)} for every path reached from one starting input."""
    found = {}
    waiting = [start]
    while waiting:
        inputs = waiting.pop()
        values = [(z3.Real(name), z3.RealVal(str(inputs[name]))) for name in inputs]
        tracer = Tracer(lambda c, _, v=values: z3.is_true(z3.simplify(z3.substitute(c, *v))))
        result = call_symbolically(function, arguments, tracer)
        path = tuple(answer for _, answer in tracer.branches)
        if path in found:
            continue
        found[path] = (inputs, result)
        conditions = tracer.path_condition()
        for n in range(len(conditions)):
            new_inputs = solve(conditions[:n] + [z3.Not(conditions[n])], symbolic_names(arguments))
            if new_inputs is not None:
                waiting.append(new_inputs)
    return found


# Student ID: 269041622 | Target: check_price_range, price_in_range, compare_prices
# Technique: Concolic Testing - one starting input must lead to every path
@pytest.mark.parametrize("function, arguments, start, results", [
    (pm.check_price_range, ["minimum", "maximum"],
     {"minimum": 100.0, "maximum": 500.0}, [False, False, False, True]),
    (pm.price_in_range, ["price", "minimum", "maximum"],
     {"price": 145.0, "minimum": 100.0, "maximum": 500.0}, [False, False, True]),
    (pm.price_in_range, ["price", "minimum", None],
     {"price": 145.0, "minimum": 100.0}, [False, True]),
    (pm.compare_prices, ["first", "second"],
     {"first": 320000.0, "second": 450000.0}, ["equal", "first", "not comparable", "second"]),
])
def test_concolic_reaches_every_path(function, arguments, start, results):
    found = run_concolic(function, arguments, start)
    assert sorted(result for _, result in found.values()) == results
    for inputs, result in found.values():
        concrete = [inputs[a] if isinstance(a, str) else a for a in arguments]
        assert function(*concrete) == result


# Student ID: 269041622 | Target: filter_by_price (US-4.7) | Concolic Testing
# The generated limits are passed to the full function on the sample CSV
def test_generated_limits_drive_the_filter():
    found = run_concolic(pm.check_price_range, ["minimum", "maximum"],
                         {"minimum": 100.0, "maximum": 500.0})
    for inputs, usable in found.values():
        if usable:
            for record in pm.filter_by_price(**inputs):
                assert inputs["minimum"] <= float(record["price"]) <= inputs["maximum"]
        else:
            with pytest.raises(ValueError):
                pm.filter_by_price(**inputs)
