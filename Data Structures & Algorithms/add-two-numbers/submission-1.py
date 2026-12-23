# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        tmp1, tmp2 = l1, l2
        carry = 0
        head, tail = None, None
        while tmp1 and tmp2:
            num = tmp1.val + tmp2.val + carry
            digit = num%10
            carry = num//10
            newNode = ListNode(digit)
            if not head:
                head = newNode
                tail = newNode
            else:
                tail.next = newNode
                tail = newNode
            tmp1 = tmp1.next
            tmp2 = tmp2.next
        while tmp1:
            num = tmp1.val + carry
            digit = num%10
            carry = num//10
            newNode = ListNode(digit)
            
            tail.next = newNode
            tail = newNode
            tmp1 = tmp1.next
        while tmp2:
            num = tmp2.val + carry
            digit = num%10
            carry = num//10
            newNode = ListNode(digit)
            
            tail.next = newNode
            tail = newNode
            tmp2 = tmp2.next
        if carry:
                newNode = ListNode(carry)
                tail.next = newNode

        
        return head
