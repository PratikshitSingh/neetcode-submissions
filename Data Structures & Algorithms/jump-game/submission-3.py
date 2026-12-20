class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        jumps = [False]*n
        jumps[0] = True

        for i in range(n):
            if not jumps[i]:
                return False
            for j in range(i+1, min(i+nums[i]+1, n) ):
                jumps[j] = True
        print(jumps)
        return jumps[n-1]
