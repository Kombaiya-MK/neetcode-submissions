class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        maxCount = 0
        currentCount = 0
        i = 0
        for idx in range(len(blocks)):
            if idx - i + 1 > k:
                if blocks[i] == 'B':
                    currentCount -= 1
                i += 1
            if blocks[idx] == 'B':
                currentCount += 1
            maxCount = max(maxCount, currentCount)
        return k - maxCount