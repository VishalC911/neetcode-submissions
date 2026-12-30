class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       #Hashmap one pass -> Use seen logic for contains dupliate 
        #dict key: index value: value 
        t = target 
        seen = defaultdict(list)
        for i, v in enumerate(nums):
            dif = t - v #eg. 10 - 6 = 4
            if dif in seen: 
                return [seen[dif], i]
            seen[v] = i
        
            

            
