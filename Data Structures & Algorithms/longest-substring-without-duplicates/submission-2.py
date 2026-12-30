class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # "zxyzxyz"
        max_res = 0
        n = len(s)
        l = 0
        chars = set()
        
        for r in range(n):
            print(chars)
            while s[r] in chars:
                chars.remove(s[l])
                l+=1
            
            chars.add(s[r])
            max_res = max(max_res, r - l + 1)
           

        return max_res
                

                    
                
            
        