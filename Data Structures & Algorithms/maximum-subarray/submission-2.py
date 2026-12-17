class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = nums[0]
        best_sum = nums[0]

        for num in nums[1:]:
            current_sum = max(current_sum + num, num)
            best_sum = max(best_sum, current_sum)
        return best_sum