from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #obvious solution just sort both and return each sort log(n) + log(n)
        #count to hashmap for both compare hashmaps?
        s_map = {}
        t_map = {}

        if len(s) != len(t):
            return False

        for i in range(len(s)): 
            s_map[s[i]] = 1 + s_map.get(s[i], 0)
            t_map[t[i]] = 1 + t_map.get(t[i], 0)


        return s_map == t_map




