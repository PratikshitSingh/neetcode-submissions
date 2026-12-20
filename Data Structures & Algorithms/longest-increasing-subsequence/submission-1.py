class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        """
        1. Lets do this in quadratic T.
        2. keep track of increasing sub-sequence by comparing in nested loop 
        3. - and then compare seq[i-1]+1

        T: O(N*N)
        S: O(N)
        """
        n = len(nums)
        lis = [1]*n

        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    lis[i] = max(lis[i], lis[j]+1)
        return max(lis)