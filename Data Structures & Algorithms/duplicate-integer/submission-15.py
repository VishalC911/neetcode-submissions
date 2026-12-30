class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #Worst sort - log(n) find adjacent(n) -> nlogn
        seen = set()
        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False

            