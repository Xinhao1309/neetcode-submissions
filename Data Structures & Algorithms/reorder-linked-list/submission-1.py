# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
#

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        counter = 0
        copy1 = head 

        while copy1:
            copy1 = copy1.next
            counter += 1
        if counter <= 2:
            return 

        
        # we get the second half 
        half_counter = (counter + 1) // 2

        middle = head 

        for _ in range(half_counter - 1):
            middle = middle.next
            # we cut the two parts
        tmp = middle.next
        middle.next = None
        middle = tmp

        # we reverse the the linnkedlist from the middle onwards
        last = None
        curr = middle
        while curr:
            tmp = curr.next
            curr.next = last
            last = curr
            curr = tmp
        
        # we build the new linkedlist
        index = 0
        curr = head
        while head or last:
            if index % 2 == 0:
                head = curr.next
                curr.next = last
                last = last.next
            else:
                last = curr.next
                curr.next = head
                head = head.next
            index += 1 
            curr = curr.next
            
            
            


