class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # pair: [temp, index]

        #index,value
        for i,t in enumerate(temperatures):
            #first element not in decreasing order
            #while 3 > 
            while stack and t > stack[-1][0]:
                #pop all elments before 3 
                stackT, stackInd = stack.pop()
                res[stackInd] = i - stackInd
            stack.append((t, i))
        return res

    
    #Input : temps

    #How to change it: find the next hottest day and do curr index - hot day index

    #Out : List of those indexes

    #In the array [2, 1, 1, 3], we don't perform any pop operations while processing [2, 1, 1] 
    #because these elements are already in decreasing order. 
    #However, when we reach 3, we pop elements from the stack until the top element of the stack is no longer 
    #less than the current element. For each popped element, we compute the difference between the indices and store it
    # in the position corresponding to the popped element. 

    #when we hit 38 we pop 30 and then calculate 1-0 = 1
    #30 38 30 36

    #30:1  36: 3 - 1 = 2 36:2

    


    

    
       
        

   