import pytest
import random
import time

from methods.bubble import sort_numbers_bubble
from methods.selection import sort_numbers_selection
from methods.insertion import sort_numbers_insertion
from methods.quick import sort_numbers_quick
from methods.heap import sort_numbers_heap
from methods.lambda_sort import sort_numbers_lambda

algorithms = [
    sort_numbers_bubble,
    sort_numbers_selection,
    sort_numbers_insertion,
    sort_numbers_quick,
    sort_numbers_heap,
    sort_numbers_lambda
]

test_data = [
    [],
    [1],
    [2, 3, 1],
    [1, 0, -1, 0],
    [-10, -1, 0, 1, 10],
    [1, 2, 3, 4],
    [10, 1, 0, -1, -10],
    [5, 5, 5, 5, 5]
]

@pytest.mark.parametrize("algorithm", algorithms)
@pytest.mark.parametrize("values", test_data)
def test_correctness(algorithm, values):

    result = algorithm(values.copy())
    expected = sorted(values)

    assert result == expected, (
        f"{algorithm.__name__} failed for {values}: "
        f"expected {expected}, got {result}"
    )

@pytest.mark.parametrize("algorithm", algorithms)
@pytest.mark.parametrize("size", [100, 1000, 10000])
def test_performance(algorithm, size):

    random.seed(42)

    values = [
        random.randint(-10000, 10000)
        for _ in range(size)
    ]

    start = time.perf_counter()
    result = algorithm(values.copy())
    end = time.perf_counter()

    assert result == sorted(values)

    elapsed = (end - start) * 1000

    print(
        f"{algorithm.__name__:<25} "
        f"{size:>6} elements: "
        f"{elapsed:.3f} ms"
    )

if __name__ == "__main__":
    for size in [100, 1000, 10000]:
        for algorithm in algorithms:
            test_performance(algorithm, size)