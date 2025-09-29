import SortingProfiler

# ChatGPT says this is Timsort, I just asked it to make the most optimized and best sorting algorithm possible

class UltimateSort:
    def __init__(self, profiler: SortingProfiler, min_run: int = 32):
        self.profiler = profiler
        self.min_run = min_run  # minimum run size (typical Timsort uses 32–64)

    def sort(self, arr):
        """Public method to run the ultimate Timsort-like algorithm."""
        n = len(arr)

        # Step 1: Sort small subarrays using insertion sort
        for start in range(0, n, self.min_run):
            end = min(start + self.min_run - 1, n - 1)
            self._insertion_sort(arr, start, end)

        # Step 2: Iteratively merge runs of increasing size
        size = self.min_run
        while size < n:
            for left in range(0, n, size * 2):
                mid = min(n - 1, left + size - 1)
                right = min((left + 2 * size - 1), (n - 1))

                if mid < right:
                    self._merge(arr, left, mid, right)

            size *= 2

        return arr

    def _insertion_sort(self, arr, left, right):
        """Insertion sort for small runs."""
        for i in range(left + 1, right + 1):
            j = i
            while j > left:
                left_val = self.profiler.access_array(arr, j - 1)
                right_val = self.profiler.access_array(arr, j)
                if self.profiler.compare(right_val, left_val):
                    self.profiler.swap(arr, j, j - 1)
                else:
                    break
                j -= 1

    def _merge(self, arr, left, mid, right):
        """Merge two sorted subarrays [left..mid] and [mid+1..right]."""
        # Copy into temporary arrays
        left_part = [self.profiler.access_array(arr, i) for i in range(left, mid + 1)]
        right_part = [self.profiler.access_array(arr, i) for i in range(mid + 1, right + 1)]

        i, j, k = 0, 0, left

        # Merge back into arr
        while i < len(left_part) and j < len(right_part):
            if self.profiler.compare(left_part[i], right_part[j]):
                arr[k] = left_part[i]
                i += 1
            else:
                arr[k] = right_part[j]
                j += 1
            k += 1

        # Copy remaining elements
        while i < len(left_part):
            arr[k] = left_part[i]
            i += 1
            k += 1

        while j < len(right_part):
            arr[k] = right_part[j]
            j += 1
            k += 1
