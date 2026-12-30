import pytest
from methods.bubble import sort_numbers_bubble
from methods.selection import sort_numbers_selection
from methods.insertion import sort_numbers_insertion
from methods.quick import sort_numbers_quick
from methods.heap import sort_numbers_heap
from methods.lambda_sort import sort_numbers_lambda

algorithms = [
    sort_numbers_bubble,
    sort_numbers_heap,
    sort_numbers_insertion,
    sort_numbers_quick,
    sort_numbers_selection,
    sort_numbers_lambda
    ]

test_data = [
    [],
    [1],
    [2, 3, 1],
    [1, 0, -1, 0],
    [-10, -1, 0, 1, 10],
    [1, 2, 3, 4],
    [10, 1, 0, -1, -10]
]

@pytest.mark.parametrize("algorithm", algorithms)
@pytest.mark.parametrize("values", test_data)

def test_sorting(algorithm, values):
    for algorithm in algorithms:
        for values in test_data:
            result = algorithm(values.copy())
            expected = sorted(values)

            assert result == expected, (
                f"{algorithm.__name__} failed for {values}: "
                f"expected {expected}, got {result}"
            )