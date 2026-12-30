class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #2 pointer move when we hit -
        m = float('-inf')
        cs = 0
        for n in nums:
            if cs < 0:
                cs = 0
            cs += n
            m = max(m, cs)
        return m