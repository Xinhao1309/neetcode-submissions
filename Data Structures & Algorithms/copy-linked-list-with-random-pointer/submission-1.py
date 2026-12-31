"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]': 
        if not head:
            return None
        seen = {}
        copy = head
        while copy:
            copy_list = Node(copy.val)
            seen[copy] = copy_list
            copy = copy.next

        seen[None] = None

        copy = head
        while copy:
            curr = seen[copy]
            curr.next = seen[copy.next]
            curr.random = seen[copy.random]
            copy = copy.next
        return seen[head]

        


