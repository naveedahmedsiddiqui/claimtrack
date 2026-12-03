"""Deterministic tier calculation; no metric collector or agent invocation included."""
import math

def tier(value, mean, stddev):
    if not all(math.isfinite(x) for x in (value, mean, stddev)) or stddev <= 0:
        raise ValueError("Finite metric/baseline values and positive stddev required")
    z = (value - mean) / stddev
    return 3 if z >= 3 else 2 if z >= 2 else 1 if z >= 1 else 0
