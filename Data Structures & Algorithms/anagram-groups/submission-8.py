class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #Naive Solution 
        #Just sort every element then put them in a list 
        #which ever ones is the same those go into seperate lists 

        group = {}

        for word in strs: 
            key = ''.join(sorted(word))
            if key not in group: 
                #for that key we need a list 
                group[key] = []
                #word goes into that list 
            group[key].append(word)
        return list(group.values())



