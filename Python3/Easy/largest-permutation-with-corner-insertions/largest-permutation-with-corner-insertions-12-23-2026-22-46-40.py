from collections import deque


class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:

        dq = deque()

        for num in arr:
            if not dq or num >= dq[0]:
                dq.appendleft(num)
            else:
                dq.append(num)

        return list(dq)
