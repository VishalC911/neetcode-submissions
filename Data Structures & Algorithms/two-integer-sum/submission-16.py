class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nmap = {}
        for i,v in enumerate(nums):
            nmap[v] = i

        for i,v in enumerate(nums):
            dif = target - v
            if dif in nmap and nmap[dif] != i:
                return [i, nmap[dif]]
        return []
        
            

            
