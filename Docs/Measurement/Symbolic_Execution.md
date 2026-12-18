# Symbolic execution trees

Student ID: 269041622. Tests: `269041622/test/whitebox/symbolic_execution/` and `concolic_testing/`.

Each tree shows the decisions a function makes when its inputs are symbols instead of numbers.
**PC** is the path condition: the facts that must be true to reach that result. The tests find these
paths by running the real functions, and Z3 solves every path condition to give an input.

## `price_in_range(price, minimum, maximum)` - US-4.7

Symbols: price = P, minimum = L, maximum = H, all given.

```mermaid
flowchart TD
    A{"P < L ?"} -->|yes| R1["False<br/>PC: P < L"]
    A -->|no| B{"P > H ?"}
    B -->|yes| R2["False<br/>PC: P >= L and P > H"]
    B -->|no| R3["True<br/>PC: L <= P <= H"]
```

| Path | Path condition | Example (P, L, H) | Result |
|---|---|---|---|
| 1 | P < L | 50, 100, 500 | False |
| 2 | P >= L and P > H | 600, 100, 500 | False |
| 3 | L <= P <= H | 145, 100, 500 | True |

When a limit is `None` its decision is skipped, which leaves two paths for one limit and one path for none.

## `check_price_range(minimum, maximum)` - US-4.7

Symbols: minimum = L, maximum = H, both given.

```mermaid
flowchart TD
    A{"L < 0 ?"} -->|yes| R1["False<br/>PC: L < 0"]
    A -->|no| B{"H < 0 ?"}
    B -->|yes| R2["False<br/>PC: L >= 0 and H < 0"]
    B -->|no| C{"L > H ?"}
    C -->|yes| R3["False<br/>PC: L > H >= 0"]
    C -->|no| R4["True<br/>PC: 0 <= L <= H"]
```

| Path | Path condition | Example (L, H) | Result |
|---|---|---|---|
| 1 | L < 0 | -1, 500 | False |
| 2 | L >= 0 and H < 0 | 100, -1 | False |
| 3 | L >= 0 and H >= 0 and L > H | 500, 100 | False |
| 4 | 0 <= L <= H | 100, 500 | True |

## `compare_prices(first, second)` - US-4.9

Symbols: first = A, second = B. Prices below 5000 are weekly rents.

```mermaid
flowchart TD
    A{"(A < 5000) != (B < 5000) ?"} -->|yes| R1["not comparable<br/>PC: one rent, one sale price"]
    A -->|no| B{"A < B ?"}
    B -->|yes| R2["first<br/>PC: same kind and A < B"]
    B -->|no| C{"A > B ?"}
    C -->|yes| R3["second<br/>PC: same kind and A > B"]
    C -->|no| R4["equal<br/>PC: A = B"]
```

| Path | Path condition | Example (A, B) | Result |
|---|---|---|---|
| 1 | (A < 5000) != (B < 5000) | 115, 450000 | not comparable |
| 2 | same kind and A < B | 320000, 450000 | first |
| 3 | same kind and A > B | 320000, 190000 | second |
| 4 | A = B | 145, 145 | equal |

## What was proved

Z3 found no counterexample to these statements, so they hold for every real-number input, not only the
tested ones:

- `price_in_range` is True exactly when L <= P <= H.
- `check_price_range` is True exactly when 0 <= L <= H.
- `compare_prices` gives each answer exactly when its definition is true.

Floating-point rounding is not part of this model.
