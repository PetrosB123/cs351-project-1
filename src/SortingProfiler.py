import time
import tracemalloc

class SortingProfiler:

    def __init__(self) -> None:
        self.reset_counters()

    def reset_counters(self) -> None:
        self.time_start = 0
        self.time_passed = 0
        self.compare_counter = 0
        self.swap_counter = 0
        self.access_array_counter = 0
        self.memory_used = 0
    
    def start_timer(self) -> None:
        self.time_start = time.perf_counter()

    def end_timer(self) -> None:
        self.time_passed = time.perf_counter() - self.time_start

    def start_memory(self) -> None:
        tracemalloc.start()

    def end_memory(self) -> None:
        self.memory_used = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()


    def compare(self, a, b) -> bool:
        self.compare_counter += 1
        if a <= b: return True
        else: return False

    def swap(self, arr, i, j) -> None:
        self.swap_counter += 1
        i_copy = arr[i]
        arr[i] = arr[j]
        arr[j] = i_copy

    def access_array(self, arr, index):
        self.access_array_counter += 1
        return arr[index]

    def get_metrics(self) -> dict:
        return {"time":self.time_passed, "memory": self.memory_used,"comparisons": self.compare_counter, "swaps": self.swap_counter, "array accesses": self.access_array_counter}