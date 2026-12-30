class Solution:
    def isValid(self, s: str) -> bool:
        matchings = {')' : '(', ']' : '[', '}' : '{'}
        stack = []

        for c in s:
            if c in matchings:
                if stack and stack[-1] == matchings[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
       
        if not stack:  
            return True
        else:
            return False
        


