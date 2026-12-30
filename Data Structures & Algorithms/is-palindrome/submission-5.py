class Solution:
    def isPalindrome(self, s: str) -> bool:
        # l, r = 0, len(s)-1
        # while l < r:
        #     #check if they are the same and move them both in one
        #     #leet doing this until l == r if l gets to r then it is a palindrome
        #     while l < r and not s[l].isalnum():
        #         l+=1
        #     while r > l and not s[r].isalnum():
        #         r-=1
        #     if s[l].lower() != s[r].lower():
        #         return False
        #     l+=1
        #     r-=1
        # return True


        n = ""
        for c in s:
            if c.isalnum():
                n += c.lower()
        return n == n[::-1]

        #another way is to delete any punctuation and spaces and make it lower and check the reverse
            

            