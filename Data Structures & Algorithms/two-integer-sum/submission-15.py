class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nmap = {}
        for i,v in enumerate(nums):
            dif = target - v
            if dif in nmap: 
                return [nmap[dif], i ]
            nmap[v] = i
        
            

            
