class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        #Pattern: MS 
        #Clue: Next Greater 
        #Time: 
        #Space: 

        # res = [-1] * len(nums1)
        # n1m = {}
        # for i,v in enumerate(nums1):
        #     n1m[v] = i
        # print(n1m)

        # for i in range(len(nums2)):
        #     if nums2[i] not in n1m:
        #         continue
        #     #check next greater 
        #     for j in range(i + 1, len(nums2)):
        #         if nums2[j] > nums2[i]:
        #             idx = n1m[nums2[i]]
        #             res[idx] = nums2[j]
        #             break
        # return res


        stack = []
        res = [-1] * len(nums1)
        n1m = {}
        for i,v in enumerate(nums1):
            n1m[v] = i
        print(n1m)

        for n2 in nums2:
            #index of stack[-1] in nums1 -> res[idx] = n2 
            while stack and n2 > stack[-1]:
                top = stack.pop()
                if top in n1m:
                    idx = n1m[top]
                    res[idx] = n2
            stack.append(n2)
        return res





            
            



        