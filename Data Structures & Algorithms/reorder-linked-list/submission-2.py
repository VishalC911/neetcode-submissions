# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        listStack: list[ListNode] = []
        nh = head
        while nh:
            listStack.append(nh)
            nh = nh.next
        l, r = 0, len(listStack) - 1
        while l < r:
            listStack[l].next = listStack[r]
            listStack[r].next = listStack[l+1]
            l += 1
            r -= 1
        if len(listStack) % 2:
            listStack[r].next = None
        else:
            listStack[r+1].next = None






