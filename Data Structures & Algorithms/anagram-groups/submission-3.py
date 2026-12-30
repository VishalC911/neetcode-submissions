class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            ss = ''.join(sorted(s))
            res[ss].append(s)
        return list(res.values())
        


        #key is "a","c","t" and then check what all has that




            

        