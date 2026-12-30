class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 5:
            return True
        for num in range(2, int(n**0.5)):
            if num not in (2, 3, 5) and n % num == 0:
                return False
            elif n % num == 0:
                return True
        return False