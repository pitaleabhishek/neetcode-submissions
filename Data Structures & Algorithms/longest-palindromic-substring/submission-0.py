class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = s[0]

        for i in range(len(s)):
            #odd
            j=1
            while i-j >= 0 and i+j<len(s) and s[i-j]==s[i+j]:
                if len(s[i-j:i+j+1]) > len(best):
                    best = s[i-j:i+j+1]
                j += 1
            j=0
            while i-j >= 0 and i+j+1<len(s) and s[i-j]==s[i+j+1]:
                if len(s[i-j:i+j+2]) > len(best):
                    best = s[i-j:i+j+2]
                j += 1
        return best