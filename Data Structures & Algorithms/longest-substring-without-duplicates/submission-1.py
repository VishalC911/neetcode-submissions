class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #use set for duplictes and just shift from left on diplicate
        charset = set()
        l = 0
        res = 0
        for r in range(len(s)):
            while s[r] in charset:
                charset.remove(s[l])
                l+=1
            charset.add(s[r])
            res = max(res, r-l+1)
        return res
        

        