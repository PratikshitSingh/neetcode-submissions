class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1                          # empty prefix: 1 way

        for i in range(1, n + 1):          # dp[i] = ways to decode s[:i]
            if s[i-1] != '0':              # last digit stands alone
                dp[i] += dp[i-1]
            if i >= 2 and 10 <= int(s[i-2:i]) <= 26:   # last two digits form a letter
                dp[i] += dp[i-2]
        return dp[n]