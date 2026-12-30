# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        l = r = dummy

        # Move r n steps ahead
        for _ in range(n):
            r = r.next  

        # Move both until r hits the last node
        while r.next:
            l = l.next
            r = r.next

        # Remove the nth node from the end (l is the predecessor)
        l.next = l.next.next

        return dummy.next
