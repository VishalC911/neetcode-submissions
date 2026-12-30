class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        #each number goes to an indices
        for i,n in enumerate(nums):
            hashmap[n] = i

        for i,n in enumerate(nums):
            dif = target - n
            if dif in hashmap and hashmap[dif] != i:
                return [i, hashmap[dif]]
            

        #3 4 5 6 
        #0 1 2 3

        #Target = 7


        #base case
        #add each numbers with each other number
        #if any of these combos equall the target return this

        # n = len(nums)

        # for i in range(n):
        #     for j in range(n):
        #         if i != j:
        #             if nums[i] + nums[j] == target:
        #                 return [i,j]
        # return None
            

        