"""Wilson score interval and missing-outcome bounds for a synthetic sample."""
from math import sqrt


def estimate(enabled, readable, restricted, unavailable):
    if not 0 <= enabled <= readable or readable <= 0 or min(restricted, unavailable) < 0:
        raise ValueError("Inconsistent counts")
    z = 1.96
    share = enabled / readable
    scale = 1 + z**2 / readable
    center = (share + z**2 / (2 * readable)) / scale
    radius = z * sqrt((share * (1 - share) + z**2 / (4 * readable)) / readable) / scale
    total = readable + restricted + unavailable
    return (center - radius, center + radius), (enabled / total, (enabled + total - readable) / total)


if __name__ == "__main__":
    print(estimate(20, 80, 12, 8))
