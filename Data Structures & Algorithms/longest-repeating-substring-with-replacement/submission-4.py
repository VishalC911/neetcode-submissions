class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #Window with a Counter in it? Ghost Replace max times and record highest len
        res = 0
        l = 0
        count = {}
        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1
            maxFreq = max(count.values())

            #if window is invalid 
            #Example 2 at the end window is 7 long with 4a 3b k = 1 MF = 4  window = 7
            # 7 - 4 = 3 replacements needed but k = 1 so shrink window until only 1 is needed 
            while (r - l + 1) - maxFreq > k:
                #then shrink the window 
                count[s[l]] -= 1
                l+=1  
            
            res = max(res, r - l + 1)


                      
            


        return res

        
