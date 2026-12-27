class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:

        max_len = 2 * (r - l) + 1
        if n > max_len or n < 3:
            return [-1]

        peak_idx = max(1, n - 1 - (r - l))
        if peak_idx > n - 2:
            return [-1]

        arr = [0] * n
        arr[peak_idx] = r

        for i in range(peak_idx - 1, -1, -1):
            arr[i] = arr[i + 1] - 1

        for i in range(peak_idx + 1, n):
            arr[i] = arr[i - 1] - 1

        return arr
