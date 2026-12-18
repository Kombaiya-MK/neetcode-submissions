class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        maxOnes = 0
        currentZeros = 0
        for right in range(len(nums)):

            if nums[right] == 0:
                currentZeros += 1
            
            while currentZeros > k:
                if nums[left] == 0:
                    currentZeros -= 1
                left += 1
                
            maxOnes = max(maxOnes, right - left + 1)
        return maxOnes