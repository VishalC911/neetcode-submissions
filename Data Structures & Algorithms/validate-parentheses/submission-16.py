class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        cto = { ")" : "(", "]" : "[", "}" : "{" }
        for sym in s:
            if sym in cto:
                if stack and stack[-1] == cto[sym]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(sym)

        return not stack
        