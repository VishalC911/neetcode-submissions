class Solution:
    def get_count(self, p):
        return p[1]

    
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Hashmap solution

        # n,v = val, count
        counts = Counter(nums) # 1: 1 2: 2 3:3

        #turn into a list 
        pairs = list(counts.items())

        #sort list on the second element
        pairs.sort(key = self.get_count, reverse=True)
        print(pairs)

        res = []

        #just return the keys now as a list k of them
        for i in range(k): 
            #grab first element for each tuple 
            num = pairs[i][0]
            res.append(num)

        return res
            




            
            


        