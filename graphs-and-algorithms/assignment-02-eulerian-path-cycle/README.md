# Eulerian Path and Cycle Check for Directed Graphs

Checks whether a randomly generated directed graph has an Eulerian path or an Eulerian cycle.

## How it works

1. Generate `n` randomly between 20 and 50.
2. Build an `n × n` adjacency matrix where each entry is randomly 0 or 1.
3. Compute the path matrix as `A + A² + ... + Aⁿ`, keeping only whether each entry is nonzero.
4. Check the conditions below.

## Conditions

**Eulerian path** requires both:
- **Semi-connected:** for every pair `i, j`, there is a path `i → j` or `j → i`.
- **Degree balance:** at most one vertex has `out - in = 1` (start), at most one has `in - out = 1` (end), and all other vertices have equal in and out degrees.

**Eulerian cycle** requires both:
- **Strongly connected:** for every pair `i, j`, there is a path `i → j` and a path `j → i`.
- **Equal degrees:** every vertex has in-degree equal to out-degree.

## Requirements

- Python 3
- NumPy

## Usage

```
python HW2.py
```

Output: `n`, the results of each check, and whether an Eulerian path and an Eulerian cycle exist.

## Notes

- Each power of `A` is clipped to 0/1 to avoid integer overflow. This doesn't affect whether a path exists.
- An isolated vertex (no edges) makes the graph not strongly connected, which is slightly stricter than the usual definition.
- With a random 50% density matrix, the degree conditions are almost never met, so the result will nearly always be `False`. To test a positive case, replace `adj` and `n` with a small hand-made graph.
