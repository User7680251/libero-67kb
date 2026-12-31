"""Select LIBERO tasks and generate repeatable starting conditions."""

SUITES = ("spatial", "object", "goal", "long")
PLUS = (2402, 2518, 2591, 2519)
HORIZON = (220, 280, 300, 520)
BASKET = [(1, b) for b in range(10)] + [(3, b) for b in (0, 1, 7)]


def seed(a, b, j):
    return 41143 + 100000 * a + 53 * b + j


def push_seed(a, b, j):
    return 38625975 + 100 * (b + (10 if a == 3 else 0)) + j


def cases(test):
    if test == "disturb":
        for a, b in BASKET:
            for j in range(30, 50):
                yield a, b, j
    else:
        for a, count in enumerate(PLUS if test == "plus" else [10] * 4):
            for b in range(count):
                for j in range(1 if test == "plus" else 50):
                    yield a, b, j
