class Solution:
    def longestPalindrome(self, s: str) -> str:

        res = ''
        max_len = 0
        res_indx = 0

        for i in range(len(s)):
            # odd
            l = r = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                # if palindrome is larger than cur palindrome
                if (r - l + 1) > max_len:
                    res_indx = l
                    max_len = r - l + 1
                
                l -= 1
                r += 1


            #even
            l,r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                # if palindrome is larger than cur palindrome
                if (r - l + 1) > max_len:
                    res_indx = l
                    max_len = r - l + 1
                
                l -= 1
                r += 1

        return s[res_indx: res_indx + max_len]