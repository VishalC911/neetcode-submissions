from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #hdict + count 
        smap = defaultdict(int)
        tmap = defaultdict(int )

        if len(s) != len(t): 
            return False 
        
        for i in range(len(t)): 
            smap[s[i]] += 1
            tmap[t[i]] += 1
        
        return tmap == smap

       



