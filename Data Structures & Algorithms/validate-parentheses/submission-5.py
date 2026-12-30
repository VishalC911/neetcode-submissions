class Solution:
    def isValid(self, s: str) -> bool:
        #for each closing goes to each opening
        h = {')' : '(', ']' : '[', '}' : '{'}
        stack = []

        #([])
        #so if we see a ) then we can push 

        for c in s:
            #checking if c is a key int he hahsmap
            if c in h:
                if stack and stack[-1] == h[c]:
                    stack.pop()
                else:
                    return False
            #if its open then can keep adding
            else:
                stack.append(c)
        if not stack:
            return True
        return False



