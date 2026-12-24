class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n <= 1:
            return n

        left, right = 1, n

        while left <= right:
            mid = left + (right - left) // 2

            if mid * mid <= n:
                left = mid + 1
            else:
                right = mid - 1

        return right