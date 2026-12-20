class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        n = len(s)

        for i in range(n):
            # odd
            cnt = 1
            l, r = i-1, i+1
            while l>=0 and r<n:
                if s[l]==s[r]:
                    cnt += 1
                    l -= 1
                    r += 1
                else:
                    break
            res += cnt


            # even
            cnt = 0
            l, r = i, i+1
            while l>=0 and r<n:
                if s[l]==s[r]:
                    cnt += 1
                    l -= 1
                    r += 1
                else:
                    break
            res += cnt
        
        return res
