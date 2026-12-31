# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
#

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        copy = head
        copy2 = head
        lst = []

        while copy is not None:
            lst.append(copy)
            copy = copy.next
             
        
        curr = lst.pop(0)
        index = 1
        while lst:
            if index % 2 == 0:
                copy2 = lst.pop(0)
            else: 
                copy2 = lst.pop()
            index += 1
            curr.next = copy2
            curr = curr.next
        
        curr.next = None
        