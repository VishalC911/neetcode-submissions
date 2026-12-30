class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #return sorted(s) == sorted(t)
        if len(s) != len(t):
            return False
        
        l = len(s)
        
        cs = {}
        ct = {}

        for i in range(l):
            cs[s[i]] = cs.get(s[i],0)+1
            ct[t[i]] = ct.get(t[i],0)+1
        return cs == ct
        
