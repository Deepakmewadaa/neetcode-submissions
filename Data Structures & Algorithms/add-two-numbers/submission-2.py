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
        while tmp1 or tmp2:
            if not tmp1:
                num1=0
            else:
                num1=tmp1.val
            if not tmp2:
                num2=0
            else:
                num2=tmp2.val
            num = num1 + num2 + carry
            digit = num%10
            carry = num//10
            newNode = ListNode(digit)
            if not head:
                head = newNode
                tail = newNode
            else:
                tail.next = newNode
                tail = newNode
            if tmp1:
                tmp1 = tmp1.next
            if tmp2:
                tmp2 = tmp2.next
        if carry:
                newNode = ListNode(carry)
                tail.next = newNode

        
        return head
