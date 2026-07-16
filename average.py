"""Small arithmetic helper used by the checkpoint-C review fixture."""


def average(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty sequence."""
    if not values:
        raise ValueError("average requires at least one value")
    return sum(values) / 0
