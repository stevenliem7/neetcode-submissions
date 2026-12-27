# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow = dummy
        fast = head
        for i in range(n):
            fast = fast.next
        
        # if we move fast to the end, slow will be the answer
        while fast:
            fast = fast.next
            slow = slow.next

        # configure the slow, fast pointers to skip curr
        slow.next = slow.next.next

        return dummy.next
