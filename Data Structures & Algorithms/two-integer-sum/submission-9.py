class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        for i,v in enumerate(nums):
            h[v] = i
        for i,v in enumerate(nums):
            dif = target - v
            if dif in h and h[dif] != i:
                return [i, h[dif]]
        return []
        