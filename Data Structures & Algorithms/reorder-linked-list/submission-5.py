# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # we get the second half of the LinkedList
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        if slow is head:
            return
        second = slow.next
        slow.next = None

        # we reverse the second half of the LinkedList

        prev = None 

        while second: 
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        # now we merge the two parts 

        index = 0
        curr = head
        while prev or head:
            if index % 2 == 0:
                head = curr.next
                curr.next = prev
                prev = prev.next
            else:
                prev = curr.next
                curr.next = head
                head = head.next
            index += 1 
            curr = curr.next





