class Solution:
    def longestPalindrome(self, s: str) -> str:
        l, r = -1, -1
        res = 0
        def helper(left,right):
            nonlocal res, l, r

            while left>=0 and right<len(s) and s[left]==s[right]:
                left -= 1
                right += 1
            if res < (right-left+1): 
                l, r = left+1, right-1
                res = (right-left+1)

        for i in range(len(s)):
            helper(i, i)
            helper(i, i+1)

        return s[l:r+1]
