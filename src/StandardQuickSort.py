import SortingProfiler

class StandardQuickSort:
    def __init__(self, profiler: SortingProfiler):
        self.profiler = profiler

    def sort(self, arr):
        """Public method to run quicksort on an array."""
        self._quicksort(arr, 0, len(arr) - 1)
        return arr

    def _quicksort(self, arr, low, high):
        """Recursive quicksort implementation."""
        if low < high:
            pivot_index = self._partition(arr, low, high)
            self._quicksort(arr, low, pivot_index - 1)
            self._quicksort(arr, pivot_index + 1, high)

    def _partition(self, arr, low, high):
        """
        Partition function using the last element as pivot.
        Rearranges elements so that all elements <= pivot are on the left,
        and all elements > pivot are on the right.
        """
        pivot_value = self.profiler.access_array(arr, high)
        i = low - 1

        for j in range(low, high):
            current_value = self.profiler.access_array(arr, j)
            if self.profiler.compare(current_value, pivot_value):
                i += 1
                self.profiler.swap(arr, i, j)

        self.profiler.swap(arr, i + 1, high)
        return i + 1