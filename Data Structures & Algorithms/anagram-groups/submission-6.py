class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #Map character count of each string to list of anagrams

        #for each string 
        for s in strs: 
            count = [0] * 26
            #for each character in each string 
            for c in s:
                #this 
                count[ord(c) - ord("a")] += 1
            
            res[tuple(count)].append(s)

        return list(res.values())

            
