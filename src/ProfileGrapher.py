import matplotlib.pyplot as plt
import math
import numpy as np

class ProfileGrapher:

    def __init__(self, other_axis, title = "QuickSort Testing") -> None:
        self.title = title
        self.change_axes(other_axis)
        self.a = 0
        self.b = 0

    def change_title(self, title):
        self.title = title

    def graph_all(self):
        self.graph_with_theoretical()
        plt.show()

    def change_axes(self, other_axis) -> None:
        self.arr_lengths = np.asarray([10, 50, 100, 500, 1000], float)
        self.arr_lengths_extra = np.asarray([10, 50, 100, 500, 1000, 2000, 5000], float)
        self.other_axis = other_axis
        self.times = np.asarray(other_axis[1:], float)
        self.label = other_axis[0]
        self.fit_models()

    # This part is weird, I Googled how to do this and had AI explain it to help me do this.
    def fit_models(self):
        # Power law fit (T = a * N^b)
        logN = np.log10(self.arr_lengths)
        logT = np.log10(self.times)
        slope, intercept = np.polyfit(logN, logT, 1)
        self.a_power = 10 ** intercept
        self.b_power = slope
        self.pred_power = self.a_power * (self.arr_lengths ** self.b_power)

        # n log n fit (T = c * N log N)
        NlogN = self.arr_lengths * np.log(self.arr_lengths)
        c, _, _, _ = np.linalg.lstsq(NlogN.reshape(-1, 1), self.times, rcond=None)
        self.c_nlogn = c[0]
        self.pred_nlogn = self.c_nlogn * NlogN

        # Linear fit (T = d * N)
        d, _, _, _ = np.linalg.lstsq(self.arr_lengths.reshape(-1, 1), self.times, rcond=None)
        self.d_linear = d[0]
        self.pred_linear = self.d_linear * self.arr_lengths

        # Compare errors
        self.error_power = np.mean((self.times - self.pred_power) ** 2)
        self.error_nlogn = np.mean((self.times - self.pred_nlogn) ** 2)
        self.error_linear = np.mean((self.times - self.pred_linear) ** 2)

        # Determine best model
        min_error = min(self.error_power, self.error_nlogn, self.error_linear)

        if min_error == self.error_power:
            self.best_model = "power"
            print(f"{self.label} ~ N^{self.b_power:.3f}")
        elif min_error == self.error_nlogn:
            self.best_model = "nlogn"
            print(f"{self.label} ~ N log N")
        else:
            self.best_model = "linear"
            print(f"{self.label} ~ N")


    def project_time_power(self, N):
        return self.a_power * (N ** self.b_power)

    def project_time_nlogn(self, N):
        return self.c_nlogn * N * math.log(N)
    
    def project_time_linear(self, N):
        return self.d_linear * N
    
    def graph_with_theoretical(self):
        fig, ax3 = plt.subplots(figsize=(10, 10))
        # Standard scale with projections
        ax3.plot(self.arr_lengths, self.other_axis[1:], 'bo-', label='Empirical', markersize=8)
        if self.best_model == "power":
            theoretical_projected = [self.project_time_power(n) for n in self.arr_lengths_extra]
        elif self.best_model == "nlogn":
            theoretical_projected = [self.project_time_nlogn(n) for n in self.arr_lengths_extra]
        elif self.best_model == "linear":
            theoretical_projected = [self.project_time_linear(n) for n in self.arr_lengths_extra]
        ax3.plot(self.arr_lengths_extra, theoretical_projected, 'r--', label='Projected', linewidth=2)
        ax3.set_xlabel('Input Size (N)')
        ax3.set_ylabel(self.other_axis[0])
        ax3.set_title(f"{self.title} Empirical VS Projected")
        ax3.legend()
        ax3.grid(True, alpha=0.3)