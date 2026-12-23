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

        prev, curr = None, head
        dummy = Node(0)
        h = {}
        while curr:
            
            newNode = Node(curr.val)
            h[curr] = newNode
            if not dummy.next:
                dummy.next = newNode
            if prev:
                prev.next = newNode
            prev = newNode
            curr = curr.next
        
        curr = head
        
        while curr:
            h[curr].random = h.get(curr.random)
            curr = curr.next
        
        return dummy.next