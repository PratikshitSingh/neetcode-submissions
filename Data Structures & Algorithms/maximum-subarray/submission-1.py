class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        1. If sum goes below zero - then reset
        2. Else - add the new element and compare with best_max
        """
        current_sum = 0
        best_sum = nums[0]

        for n in nums:
            current_sum = max(current_sum+n, n)
            best_sum = max(best_sum, current_sum)
        return best_sum