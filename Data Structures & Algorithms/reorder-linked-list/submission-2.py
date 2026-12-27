# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # odd, follow counts -> 0, 1, 2, 3
        # even, follow n-1, n-2, n-3, etc
        # ex: length = 4, odd = 0, 1.     even = 3, 2
        slow = fast = head

        # first get to middle of the list
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # this split the list in half, left side iterates normally

        # right side iterates backwards (so reverse the linked list)
        prev = None
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp

        # join the linked list
        first, second = head, prev
        while second.next:
            temp_first = first.next
            temp_second = second.next

            first.next = second
            second.next = temp_first

            first = temp_first
            second = temp_second
