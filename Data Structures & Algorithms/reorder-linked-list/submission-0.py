# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #alternate between start and end of a list
        #take the first half of the list and merge id with the end half of the list 
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #we are at the start of the second half
        second = slow.next

        #split first and second half
        slow.next = None

        prev = None
        #reverse second half
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        #merge the 2 halfs
        first = head
        second = prev

        #merge
        while second:
            tmp1 = first.next
            tmp2 = second.next
            first.next = second
            second.next = tmp1
            first = tmp1
            second = tmp2






