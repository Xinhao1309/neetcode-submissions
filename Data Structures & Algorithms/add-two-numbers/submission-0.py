# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) ->  Optional[ListNode]:
        result_prev = prev_node = ListNode(0)
        carry = 0
        while l1 or l2 or carry == 1:
            if l1 and l2:
                value = l1.val + l2.val + carry
                l1, l2 = l1.next, l2.next
            elif not l1 and not l2:
                value = carry
            elif not l1:
                value = l2.val + carry
                l2 = l2.next
            else:
                value = l1.val + carry
                l1 = l1.next
            
            if value > 9:
                carry = 1 
            else:
                carry = 0
            val = value % 10 

            curr = ListNode(val)

            prev_node.next = curr
            prev_node = curr
        return result_prev.next
            

                

