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

        # join the linked list, alternatively swapping ptrs
        while prev.next:
            temp_first = head.next
            temp_second = prev.next

            head.next = prev
            prev.next = temp_first

            head = temp_first
            prev = temp_second
