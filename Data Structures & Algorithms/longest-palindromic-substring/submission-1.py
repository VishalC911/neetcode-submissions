class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        #Base Cases 
        if not s:
            return ''
        if len(s) == 1:
            return s[0]

        res = ''

        for i in range(len(s)):
            # odd
            print('in odd')
            l = r = i
            while l >= 0 and r < len(s):
                # palindrome
                if s[l] == s[r]:
                    # if palindrome is larger than cur palindrome
                    if len(s[l:r+1]) > len(res):
                        res = s[l:r+1]
                        print(res)
                    l -= 1
                    r += 1
                # not palindrome
                else:
                    break

            # even letters
            l, r = i, i + 1
            while l >= 0 and r < len(s):
                # palindrome
                if s[l] == s[r]:
                    # if palindrome is larger than cur palindrome
                    if len(s[l:r+1]) > len(res):
                        res = s[l:r+1]
                        print(res)
                    l -= 1
                    r += 1
                # not palindrome
                else:
                    break

        return res