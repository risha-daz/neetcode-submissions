# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head: return head
        curr = head
        next_ = curr.next
        prev = None

        while True:
            curr.next = prev
            if not next_:
                return curr
            prev = curr
            curr = next_
            next_ = next_.next

            
            
