class Solution:
    def climbStairs(self, n: int) -> int:
        if n<4: return n

        tmp_2, tmp_1 = 2, 3
        res = 0

        for i in range (4, n+1):
            res = tmp_1 + tmp_2
            tmp_2 = tmp_1
            tmp_1 = res
        return res