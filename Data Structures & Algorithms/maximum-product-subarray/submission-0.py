class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min_product = 1
        max_product = 1
        best_product = nums[0]

        for num in nums:
            tmp = max_product * num
            max_product = max(min_product*num, max_product*num, num)
            min_product = min(min_product*num, tmp, num)
            
            best_product = max(best_product, max_product)
        return best_product