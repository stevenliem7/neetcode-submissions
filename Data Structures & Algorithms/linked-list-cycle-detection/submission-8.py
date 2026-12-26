# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        
        slow = fast = head

        while slow and slow.next:
            if fast and fast.next:
                fast = fast.next.next
            if fast == slow:
                return True
            slow = slow.next
        
        return False


        