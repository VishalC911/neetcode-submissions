class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        #Pattern: MS 
        #Clue: Next Greater 
        #Time: 
        #Space: 

        res = [-1] * len(nums1)
        n1m = {}
        for i,v in enumerate(nums1):
            n1m[v] = i
        print(n1m)

        for i in range(len(nums2)):
            if nums2[i] not in n1m:
                continue
            #check next greater 
            for j in range(i + 1, len(nums2)):
                if nums2[j] > nums2[i]:
                    idx = n1m[nums2[i]]
                    res[idx] = nums2[j]
                    break
        return res
            
            



        