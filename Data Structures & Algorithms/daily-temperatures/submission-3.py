class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:


        #Pattern: Monotonic Stack -> Decreasing Order
        #Clue: Find Next Greatest Element 
        #Time: O(n) -> element pushed one and popped at most once(2n operation)
        #Space: O(n) arr + O(n) stack -> 2n -> N 

        #Brute Force: Look thru whole array for each one and see how many 

        #1. Add element to stack 
        res = [0] * len(temperatures)
        stack = [] # pair: [temp, index]
        for i,t in enumerate(temperatures): 
            #2. is stack empty and if temp greater than top of stack 
            while stack and t > stack[-1][0]: 
                stackT, stackInd = stack.pop()
                #3. How many days to find greater temp? -> Current - Index of Top 
                res[stackInd] = (i - stackInd)
            #4. Then we can add our current temp and index 
            stack.append([t, i])
        return res
            




        

