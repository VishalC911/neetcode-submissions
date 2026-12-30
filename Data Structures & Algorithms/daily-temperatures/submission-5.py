class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #Pattern - ms
        #Time - O(n) -> one push one pop max 
        #Space - O(n) space for arr and stack
        n = len(temperatures)
        res = [0] * n
        stack = []
        for i in range(n):
            while stack and temperatures[i] > stack[-1][1]:
                idx,val = stack.pop()
                res[idx] = i - idx
            stack.append([i, temperatures[i]])
        return res





        

