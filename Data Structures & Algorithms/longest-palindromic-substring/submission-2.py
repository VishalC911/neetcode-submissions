class Solution:
    def longestPalindrome(self, s: str) -> str:

        res = ''

        for i in range(len(s)):
            # odd
            l = r = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                # if palindrome is larger than cur palindrome
                if len(s[l:r+1]) > len(res):
                    #4 elemetns 
                    res = s[l:r+1]
                    print(res)
                l -= 1
                r += 1


            #even
            l,r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                # if palindrome is larger than cur palindrome
                if len(s[l:r+1]) > len(res):
                    #4 elemetns 
                    res = s[l:r+1]
                    print(res)
                l -= 1
                r += 1

        return res