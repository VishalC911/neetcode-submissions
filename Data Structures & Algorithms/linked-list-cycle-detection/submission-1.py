# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False

        seen = set()
        c = head

        #add each one to the set
        while c:   
            if c in seen:
                return True
            seen.add(c)
            c = c.next
        
        #if nothing seen in the set so False
        return False

            

        