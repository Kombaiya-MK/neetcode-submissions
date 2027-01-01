from collections import defaultdict

class Solution:
    def countBadPairs(self, nums: list[int]) -> int:
        n = len(nums)
        totalPairs = n * (n - 1) // 2
        d = defaultdict(int)

        for i in range(n):
            diff = nums[i] - i
            totalPairs -= d[diff]
            d[diff] += 1
        return totalPairs