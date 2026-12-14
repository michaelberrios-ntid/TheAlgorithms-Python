import random
import time
from statistics import mean


from tabulate import tabulate


from sorts.bubble_sort import bubble_sort_iterative
from sorts.heap_sort import heap_sort
from sorts.insertion_sort import insertion_sort
from sorts.merge_sort import merge_sort
from sorts.quick_sort import quick_sort
from sorts.selection_sort import selection_sort


from collections.abc import Callable


SEED = 777
REPETITIONS = 10


LIST_SIZES = [625, 1250, 2500, 5000, 10000]


SORTING_ALGORITHMS = [
    bubble_sort_iterative,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    selection_sort,
    sorted,
]


def generate_datasets(size: int) -> dict[str, list[int]]:
    """Generate randomly ordered, sorted, and reverse sorted data sets."""
    rand = random.Random(SEED)
    numbers = list(range(1, size + 1))

    return {
        "Random": rand.sample(numbers, size),
        "Sorted": numbers,
        "Reverse": numbers[::-1]
    }


def measure_performance(algorithm: Callable, numbers: list[int]) -> float:
    """Return the average execution time of a sorting algorithm in milliseconds."""

    execution_times = []
    expected = sorted(numbers)

    for _ in range(REPETITIONS):
        collection = numbers.copy()

        start = time.perf_counter()
        result = algorithm(collection)
        end = time.perf_counter()

        if result != expected:
            raise ValueError(f"{algorithm.__name__} failed to sort correctly.")

        execution_times.append((end - start) * 1000)

    return mean(execution_times)


def compare_sorts() -> dict[str, list]:
    """Compare sorting algorithms across different input sizes and conditions."""

    results = {
        "Random": [],
        "Sorted": [],
        "Reverse": [],
    }

    datasets = {}

    for size in LIST_SIZES:
        datasets[size] = generate_datasets(size)

    for condition in results:
        for algorithm in SORTING_ALGORITHMS:
            record = [algorithm.__name__]

            for size in LIST_SIZES:
                numbers = datasets[size][condition]
                average_time = measure_performance(algorithm, numbers)
                record.append(average_time)

            results[condition].append(record)

    return results


def main():
    """Execute performance tests and display the results"""
    headers = ["Algorithm"] + LIST_SIZES

    results = compare_sorts()

    for condition in results:
        print(f"\n{condition} Sorting Algorithm Results (ms)")
        print(tabulate(
            results[condition],
            headers=headers,
            tablefmt="grid",
            floatfmt=".6f"
        ))


if __name__ == "__main__":
    main()