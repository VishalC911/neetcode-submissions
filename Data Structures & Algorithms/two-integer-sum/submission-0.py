class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}

        for i,n in enumerate(nums):
            #get the indices of the first one if the cooreponding in the hash map then we can return it
            dif = target - n #n is the actual value and i is the index
            if dif in prevMap:
                return [prevMap[dif], i]
            #Update the hashmap
            prevMap[n] = i
        return
        

        