class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = ''
        for c in s:
            if c.isalnum():
                res += c
            res = res.replace(' ', '').lower()
        return res==res[::-1]