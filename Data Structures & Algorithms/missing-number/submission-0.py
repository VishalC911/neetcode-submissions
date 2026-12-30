class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        #expected sum - reality sum
        expected = sum(range(len(nums) + 1))
        real = sum(nums)

        return expected - real
