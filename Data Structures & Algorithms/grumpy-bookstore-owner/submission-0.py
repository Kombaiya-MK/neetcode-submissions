class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        alreadySatisfied = 0
        currentGain = 0
        maxGain = 0
        left = 0
        for right in range(len(customers)):
            if grumpy[right] == 0:
                alreadySatisfied += customers[right]
            
            else:
                currentGain += customers[right]

            if right - left + 1 > minutes:
                if grumpy[left] == 1:
                    currentGain -= customers[left]
                left += 1
            maxGain = max(maxGain, currentGain)
        return alreadySatisfied + maxGain