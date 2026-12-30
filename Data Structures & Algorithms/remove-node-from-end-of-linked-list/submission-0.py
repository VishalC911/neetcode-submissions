# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #1st pass
        curr = head
        N = 0
        
        #now N has the value of the length of the list
        while curr:
            N += 1
            curr = curr.next
        
        removeIndex = N - n
        if removeIndex == 0:
            return head.next
        
        #remove that element
        curr = head
        for i in range(N - 1):
            if(i + 1) == removeIndex:
                #just skip this one element
                curr.next = curr.next.next
                break
            curr = curr.next
        return head
        
        
        

    
        