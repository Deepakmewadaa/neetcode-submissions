# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # BRUTE FORCE
        # l = 0
        # tmp = head
        # while tmp:
        #     l+=1
        #     tmp=tmp.next
        # arr = [0]*l
        # tmp = head
        # for i in range(l):
        #     arr[i] = tmp
        #     # print(arr[i].val)
        #     tmp = tmp.next
        # l, r = 1, l-1
        # curr_index=0
        # curr = arr[0]
        # while l<=r:
        #     if curr_index%2==0:
        #         curr.next = arr[r]
        #         r-=1

        #     else:
        #         curr.next = arr[l]
        #         arr[l].next = None
        #         l+=1
        #     curr = curr.next
        #     curr_index+=1
        # curr.next = None

        s, f = head, head
        while f and f.next:
            s = s.next
            f = f.next.next
        l1, l2 = head, s.next
        s.next = None

        # Reverse the second half
        curr, prev = l2, None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        l2 = prev
        while l1 and l2:
            tmp1 = l1.next
            tmp2 = l2.next
            l1.next = l2
            l2.next = tmp1
            l2 = tmp2
            l1 = tmp1

