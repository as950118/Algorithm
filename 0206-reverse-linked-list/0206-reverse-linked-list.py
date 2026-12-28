# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prv = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = prv

            prv = cur
            cur = nxt
        return prv