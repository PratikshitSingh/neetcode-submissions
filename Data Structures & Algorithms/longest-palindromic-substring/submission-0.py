class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
        1. consider i-th element as the center and then iterate.
        2. iterate on even length & on odd length.

        T: O(N)
        S: O(1)    
        """
        res_len = 1
        res = s[0]
        n = len(s)

        for i in range(n):
            # odd
            p_len = 1
            l, r = i-1, i+1
            while l>=0 and r<n:
                if s[l]==s[r]:
                    p_len += 2
                    if p_len > res_len:
                        res_len = p_len
                        res = s[l:r+1]
                    l -= 1
                    r += 1
                else:
                    break


            # even
            p_len = 0
            l, r = i, i+1
            while l>=0 and r<n:
                if s[l]==s[r]:
                    p_len += 2
                    if p_len > res_len:
                        res_len = p_len
                        res = s[l:r+1]
                    l -= 1
                    r += 1
                else:
                    break
            if p_len > res_len:
                res_len = p_len
                res = s[l:r+1]
        
        return res
