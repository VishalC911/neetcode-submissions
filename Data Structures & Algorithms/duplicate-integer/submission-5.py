class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #1123
        nums_set = set(nums)
        return not len(nums_set) == len(nums)