class Solution:
    def closestPrimes(self, left: int, right: int) -> List[int]:
        is_prime = [True] * (right + 1)
        is_prime[0] = is_prime[1] = False
        p = 2
        while p * p <= right:
            if is_prime[p]:
                for v in range(p * p, right + 1, p):
                    is_prime[v] = False
            p += 1

        prev = -1
        best_diff = right + 1
        ans = [-1, -1]
        for v in range(left, right + 1):
            if is_prime[v]:
                if prev != -1 and v - prev < best_diff:
                    best_diff = v - prev
                    ans = [prev, v]
                prev = v
        return ans