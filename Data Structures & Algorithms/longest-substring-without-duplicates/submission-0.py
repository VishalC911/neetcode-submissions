class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #bf
        # res = 0
        # for i in range(len(s)):
        #     cset = set()
        #     for j in range(i , len(s)):
        #         #if we find a duplicate then stop
        #         if s[j] in cset:
        #             break
        #         cset.append(s[j])
        #     res = max(res, len(cset))
        # return res

        charSet = set()
        l = 0
        res = 0

        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r - l + 1)
        return res

        #xyzxyz

        #abcb

        #abcdefgb

        #loop
        #add x ->remove this  
        #add y <- l points here 
        #add z <-

        #add 2nd x
        #add 2nd y


        



        
        