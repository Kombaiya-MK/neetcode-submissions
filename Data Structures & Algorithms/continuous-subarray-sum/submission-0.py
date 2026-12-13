class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        freq = {0 : -1}
        prefixSum = 0
        
        for idx in range(len(nums)):

            prefixSum += nums[idx]
            remainder = prefixSum % k

            if remainder in freq:
                length = idx - freq[remainder]
                if length >= 2:
                    return True
            else:
                freq[remainder] = idx
        return False

        