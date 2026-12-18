"""
Student ID: 269041622
Helper for the symbolic execution and concolic testing suites (uses the Z3 solver).

SymbolicNumber stands in for a price. When the real function compares two of them, the
comparison is kept as a Z3 formula. When Python needs a True/False answer for an "if",
the tracer chooses the answer and records the condition, which gives the path condition.
"""

import z3


class Tracer:
    """Records the branch conditions met during one run of a function."""

    def __init__(self, choose):
        self.choose = choose      # function(condition, branch number) -> bool
        self.branches = []        # list of (condition, answer)

    def decide(self, condition):
        answer = self.choose(condition, len(self.branches))
        self.branches.append((condition, answer))
        return answer

    def path_condition(self):
        return [c if answer else z3.Not(c) for c, answer in self.branches]


class SymbolicBool:
    def __init__(self, formula, tracer):
        self.formula, self.tracer = formula, tracer

    def __bool__(self):
        return self.tracer.decide(self.formula)

    def __ne__(self, other):
        return SymbolicBool(self.formula != other.formula, self.tracer)

    __hash__ = None


class SymbolicNumber:
    def __init__(self, name, tracer):
        self.term, self.tracer = z3.Real(name), tracer

    def __lt__(self, other):
        return SymbolicBool(self.term < getattr(other, "term", other), self.tracer)

    def __gt__(self, other):
        return SymbolicBool(self.term > getattr(other, "term", other), self.tracer)


def solve(conditions, names):
    """Return concrete inputs that satisfy the conditions, or None if impossible."""
    solver = z3.Solver()
    solver.add(*conditions)
    if solver.check() != z3.sat:
        return None
    model = solver.model()
    return {
        name: float(model.eval(z3.Real(name), model_completion=True).as_fraction())
        for name in names
    }


def call_symbolically(function, arguments, tracer):
    """Call function, replacing each string argument by a symbolic number of that name."""
    values = [SymbolicNumber(a, tracer) if isinstance(a, str) else a for a in arguments]
    return function(*values)


def symbolic_names(arguments):
    return [a for a in arguments if isinstance(a, str)]
