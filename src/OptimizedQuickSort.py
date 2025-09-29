import SortingProfiler

class OptimizedQuickSort:
    def __init__(self, profiler: SortingProfiler, cutoff: int = 10):
        self.profiler = profiler
        self.cutoff = cutoff  # threshold for switching to insertion sort

    def sort(self, arr):
        """Public method to run optimized quicksort on an array."""
        self._optimized_quicksort(arr, 0, len(arr) - 1)
        return arr

    def _optimized_quicksort(self, arr, low, high):
        """Optimized quicksort with tail recursion elimination and cutoff to insertion sort."""
        while low < high:
            # Use insertion sort for small subarrays
            if high - low + 1 <= self.cutoff:
                self._insertion_sort(arr, low, high)
                break

            # Partition around a good pivot (median-of-three)
            pivot_index = self._median_of_three(arr, low, high)
            pivot_index = self._partition(arr, low, high, pivot_index)

            # Recurse on smaller partition first, eliminate tail recursion
            if pivot_index - low < high - pivot_index:
                self._optimized_quicksort(arr, low, pivot_index)
                low = pivot_index + 1
            else:
                self._optimized_quicksort(arr, pivot_index + 1, high)
                high = pivot_index

    def _median_of_three(self, arr, low, high):
        """Choose pivot as median of first, middle, and last element."""
        mid = (low + high) // 2
        a = self.profiler.access_array(arr, low)
        b = self.profiler.access_array(arr, mid)
        c = self.profiler.access_array(arr, high)

        # Order the three values
        if self.profiler.compare(b, a):
            self.profiler.swap(arr, low, mid)
        if self.profiler.compare(c, a):
            self.profiler.swap(arr, low, high)
        if self.profiler.compare(c, b):
            self.profiler.swap(arr, mid, high)

        return mid  # median element index

    def _partition(self, arr, low, high, pivot_index):
        """Hoare partition scheme."""
        pivot_value = self.profiler.access_array(arr, pivot_index)
        i = low - 1
        j = high + 1

        while True:
            # Move i right until arr[i] >= pivot
            while True:
                i += 1
                if not self.profiler.compare(self.profiler.access_array(arr, i), pivot_value):
                    break

            # Move j left until arr[j] <= pivot
            while True:
                j -= 1
                if not self.profiler.compare(pivot_value, self.profiler.access_array(arr, j)):
                    break

            if i >= j:
                return j  # pivot position

            self.profiler.swap(arr, i, j)

    def _insertion_sort(self, arr, low, high):
        """Insertion sort for small subarrays."""
        for i in range(low + 1, high + 1):
            j = i
            while j > low:
                left_val = self.profiler.access_array(arr, j - 1)
                right_val = self.profiler.access_array(arr, j)
                if self.profiler.compare(right_val, left_val):
                    self.profiler.swap(arr, j, j - 1)
                else:
                    break
                j -= 1
