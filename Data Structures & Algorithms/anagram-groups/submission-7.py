class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # res = defaultdict(list) #Map character count of each string to list of anagrams

        # #for each string 
        # for s in strs: 
        #     count = [0] * 26
        #     #for each character in each string 
        #     for c in s:
        #         #this 
        #         count[ord(c) - ord("a")] += 1
            
        #     res[tuple(count)].append(s)

        # return list(res.values())



        res = defaultdict(list)
        #for each string 
        for s in strs: 
            #sort it 
            sort = ''.join(sorted(s))
            #key is sorted string value is stuff that turns into that when sorted 
            res[sort].append(s)
        return list(res.values())


            
