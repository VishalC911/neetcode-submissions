class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #base case
        #add each numbers with each other number
        #if any of these combos equall the target return this

        n = len(nums)

        for i in range(n):
            for j in range(n):
                if i != j:
                    if nums[i] + nums[j] == target:
                        return [i,j]
        return None

        