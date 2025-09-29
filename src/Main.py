from StandardQuickSort import StandardQuickSort
from OptimizedQuickSort import OptimizedQuickSort
from UltimateSort import UltimateSort
from SortingProfiler import SortingProfiler
from ProfileGrapher import ProfileGrapher
import random
import sys

# Increase recursion limit to handle deep recursion
sys.setrecursionlimit(2000)


# Setup
input_sizes = [10, 50, 100, 500, 1000]

profiles = [[] for _ in range(len(input_sizes))]

profiler = SortingProfiler()
standard_sort = StandardQuickSort(profiler)
optimized_sort = OptimizedQuickSort(profiler)
ultimate_sort = UltimateSort(profiler)

standard_sort.sort([1,2,3])
optimized_sort.sort([1,2,3])
ultimate_sort.sort([1,2,3])

random.seed(54321)

# Main profiling function
def run_profiling(title):
    if "Standard" in title:
        sort = standard_sort
    elif "Optimized" in title:
        sort = optimized_sort
    elif "Ultimate" in title:
        sort = ultimate_sort
        
    for i in range(len(input_sizes)):
        if "With Randomly Sorted Arrays" in title:
            arr = random.sample(range(1, input_sizes[i] + 1), input_sizes[i])
        elif "With Randomly Sorted Arrays With Duplicates" in title:
            arr = random.choices(range(1, input_sizes[i] + 1), k=input_sizes[i])
        elif "With Already Sorted Arrays" in title:
            arr = list(range(1, input_sizes[i] + 1))
        elif "With Reverse Sorted Arrays" in title:
            arr = list(range(1, input_sizes[i] + 1))[::-1]

        profiler.reset_counters()

        profiler.start_timer()
        profiler.start_memory()
        sort.sort(arr)
        profiler.end_timer()
        profiler.end_memory()
        profiles[i] = profiler.get_metrics()

    comparisons = ["# of Comparisons"]
    swaps = ["# of Swaps"]
    array_accesses = ["Times Arrays Accessed"]
    memory = ["Memory Used"]
    times = ["Time Passed"]

    print("Array Size | Comparisons | Swaps | Array Accesses | Memory Usage | Time")
    for i in range(len(profiles)):
        space_count = int(3*(len(profiles) - i)/4)
        print(f"{input_sizes[i]} {" "*space_count} | {profiles[i]["comparisons"]} {" "*space_count} | {profiles[i]["swaps"]} {" "*space_count} | {profiles[i]["array accesses"]} {" "*space_count} | {profiles[i]["memory"]} {" "*space_count} | {profiles[i]["time"]}")
        comparisons.append(profiles[i]["comparisons"])
        swaps.append(profiles[i]["swaps"])
        array_accesses.append(profiles[i]["array accesses"])
        memory.append(profiles[i]["memory"])
        times.append(profiles[i]["time"])


    graph = ProfileGrapher(comparisons, title)
    graph.graph_all()
    graph.change_axes(swaps)
    graph.graph_all()
    graph.change_axes(array_accesses)
    graph.graph_all()
    graph.change_axes(memory)
    graph.graph_all()
    graph.change_axes(times)
    graph.graph_all()


# Standard QuickSort
# Random distribution
run_profiling("Standard QuickSort With Randomly Sorted Arrays")

# Random distribution with duplicates
run_profiling("Standard QuickSort With Randomly Sorted Arrays With Duplicates")

# Already Sorted Arrays
run_profiling("Standard QuickSort With Already Sorted Arrays")

# Reverse Sorted Arrays
run_profiling("Standard QuickSort With Reverse Sorted Arrays")


# Optimized QuickSort
# Random distribution
run_profiling("Optimized QuickSort With Randomly Sorted Arrays")

# Random distribution with duplicates
run_profiling("Optimized QuickSort With Randomly Sorted Arrays With Duplicates")

# Already Sorted Arrays
run_profiling("Optimized QuickSort With Already Sorted Arrays")

# Reverse Sorted Arrays
run_profiling("Optimized QuickSort With Reverse Sorted Arrays")


# Ultimate Sort
# Random distribution
run_profiling("Ultimate Sort With Randomly Sorted Arrays")

# Random distribution with duplicates
run_profiling("Ultimate Sort With Randomly Sorted Arrays With Duplicates")

# Already Sorted Arrays
run_profiling("Ultimate Sort With Already Sorted Arrays")

# Reverse Sorted Arrays
run_profiling("Ultimate Sort With Reverse Sorted Arrays")


