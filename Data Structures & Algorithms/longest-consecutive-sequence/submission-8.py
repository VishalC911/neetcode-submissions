class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        n = len(set_nums)
        res = 0
        for n in set_nums:
            #end of a seq
            if n + 1 not in set_nums:
                cur_seq = 1
                while n - cur_seq in set_nums: 
                    cur_seq += 1
                res = max(res, cur_seq)
        return res
                    


        