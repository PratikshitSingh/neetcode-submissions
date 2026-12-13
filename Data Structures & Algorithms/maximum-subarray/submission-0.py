class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # kadane's algorithm
        current_sum = 0
        best_sum = float("-inf")

        for n in nums:
            current_sum = max(n, current_sum+n)
            best_sum = max(best_sum, current_sum)
        return best_sum