# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 2 -> 4 -> 6 -> 8 -> 10 -> 12 -> 14 -> None
    #                    s                      f
        # 2 -> 4 -> 6 -> 8 -> 10 <- 12 <- 14 <- None
        # n

        #res : n f.next

        # 2 -> 14 -> 4 -> 12 -> 6 -> 10 -> 8


        #Find middle 
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next 
        print(slow.val)


        #Reverse Linked List from f to s 
        second = slow.next 
        prev = None 
        slow.next = None 

        while second:
            tmp = second.next 
            second.next = prev
            prev = second  
            second = tmp



        #New list from n to s and from f to s 
        first = head 
        second = prev 

        while second:
            tmp1 = first.next
            tmp2 = second.next
            
            #connect 1st -> 2nd
            first.next = second 
            #connect 2nd -> Old first
            second.next = tmp1

            #Move boht pointers foward 
            first = tmp1
            second = tmp2

        return 

       



        

        
        





        





        
        

        