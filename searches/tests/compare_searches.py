

"""
    This performance test compares the speeds and efficiencies of various searching algorithms

    author: daniel arcega
"""
import random
import time
from tabulate import tabulate
from searches import binary_search, simple_binary_search, exponential_search, fibonacci_search, ternary_search, \
    linear_search, double_linear_search, double_linear_search_recursion, sentinel_linear_search
from searches.interpolation_search import interpolation_search
from searches.jump_search import jump_search
from searches.quick_select import quick_select

SORTED_SEARCHES = [binary_search.binary_search, binary_search.exponential_search, simple_binary_search.binary_search,
                   jump_search,interpolation_search,
                   exponential_search.exponential_search,fibonacci_search.fibonacci_search,
                   ternary_search.ite_ternary_search]
UNSORTED_SEARCHES = [linear_search.linear_search,double_linear_search.double_linear_search,
                     double_linear_search_recursion.search,sentinel_linear_search.sentinel_linear_search,
                     quick_select]
SEED = 777

"""
    Compares search algorithms for number lists.
    Tests each algorithm 10 times on a list, each time searching for a different value
    The times are averaged and recorded
    
    @param: list -> The list of numbers to search
    @returns: list of avg times for each algorithm
"""
def compare_searches(searches: list, numbers: list) -> list:
    random.seed(SEED)
    queries = random.sample(range(1,len(numbers)), 10)
    results = []
    for alg in searches:
        times = []
        overflow = False
        for query in queries:
            try:
                start = time.perf_counter()
                alg(numbers, query)
                end = time.perf_counter()
                times.append(end - start)
            except RecursionError:
                overflow = True
                continue
        if overflow:
            results.append("-1")
        else:
            results.append(sum(times) / len(times) * 1000) #Time in ms

    return results



if __name__ == "__main__":
    random.seed(SEED)

    thousand = random.sample(range(1,1001),1000)
    ten_thousand = random.sample(range(1,10001),10000)
    hundred_thousand= random.sample(range(1,100001),100000)
    million = random.sample(range(1,1000001),1000000)
    ten_million = random.sample(range(1,10000001),10000000)
    headers = ["Method", "Thousand", "Ten-Thousand", "Hundred-Thousand", "Million", "Ten-Million"]

    unsorted_results_1K = compare_searches(UNSORTED_SEARCHES, thousand)
    unsorted_results_10K = compare_searches(UNSORTED_SEARCHES, ten_thousand)
    unsorted_results_100K = compare_searches(UNSORTED_SEARCHES, hundred_thousand)
    unsorted_results_1mil = compare_searches(UNSORTED_SEARCHES, million)
    unsorted_results_10mil = compare_searches(UNSORTED_SEARCHES, ten_million)
    records = []
    for i in range(len(UNSORTED_SEARCHES)):
        records.append([UNSORTED_SEARCHES[i].__name__, unsorted_results_1K[i], unsorted_results_10K[i], unsorted_results_100K[i],
                        unsorted_results_1mil[i], unsorted_results_10mil[i]])
    print("Unsorted algorithm results in ms:")
    print(tabulate(records, headers=headers, tablefmt="grid"))

    sorted_results_1K = compare_searches(SORTED_SEARCHES, sorted(thousand))
    sorted_results_10K = compare_searches(SORTED_SEARCHES, sorted(ten_thousand))
    sorted_results_100K = compare_searches(SORTED_SEARCHES, sorted(hundred_thousand))
    sorted_results_1mil = compare_searches(SORTED_SEARCHES, sorted(million))
    sorted_results_10mil = compare_searches(SORTED_SEARCHES, sorted(ten_million))
    records = []
    for i in range(len(SORTED_SEARCHES)):
        records.append(
            [SORTED_SEARCHES[i].__name__, sorted_results_1K[i], sorted_results_10K[i], sorted_results_100K[i],
        sorted_results_1mil[i], sorted_results_10mil[i]])
    print("Sorted algorithm results in ms:")
    print(tabulate(records, headers=headers, tablefmt="grid"))
