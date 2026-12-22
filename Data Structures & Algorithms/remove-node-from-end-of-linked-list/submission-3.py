# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    # def reverse(self, head: Optional[ListNode]) -> Optional[ListNode]:
    #     if not head or not head.next:
    #         return head
    #     prev, curr = None, head
    #     while curr:
    #         nxt = curr.next
    #         curr.next = prev
    #         prev = curr
    #         curr = nxt
    #     return prev
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # if not head or not head.next:
        #     return None
        # head = self.reverse(head)
        # tmp = head
        # if n==1:
        #     head = head.next
        # k = 1
        # while k!=n-1 and n!=1:
        #     k+=1
        #     tmp = tmp.next
        # if tmp.next and n!=1:
        #     tmp.next = tmp.next.next
        # head = self.reverse(head)
        # return head

        k = 0
        tmp1 = head
        while k!=n:
            tmp1 = tmp1.next
            k+=1
        dummy = ListNode()
        dummy.next = head
        tmp2 = dummy
        while tmp1:
            tmp1 = tmp1.next
            tmp2 = tmp2.next
        if tmp2.next:
            tmp2.next = tmp2.next.next
        return dummy.next


