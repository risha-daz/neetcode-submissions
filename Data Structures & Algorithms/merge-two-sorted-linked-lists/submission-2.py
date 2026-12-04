# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        left = list1
        right = list2

        if not left:
            return right
        if not right:
            return left

        res = []

        while left or right:
            if left and (not right or left.val <= right.val):
                res.append(left)
                left = left.next
            elif right:
                res.append(right)
                right=right.next

        for i in range(1,len(res)):
            res[i-1].next = res[i]
        return res[0]


            