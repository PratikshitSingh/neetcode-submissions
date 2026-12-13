class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min_p, max_p = nums[0], nums[0]
        current_p = nums[0]
        res = nums[0]

        for n in nums[1:]:
            tmp = max_p
            max_p = max(max_p*n, min_p*n, n) # max_p is changing here
            min_p = min(tmp*n, min_p*n, n)
            res = max(res, max_p, min_p)

        return res