class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        stack = []
        current = 0

        for ch in s:
            if ch == "(":
                stack.append(current)
                current = 0
            else:
                previous = stack.pop()
                current = previous + max(2 * current, 1)

        return current