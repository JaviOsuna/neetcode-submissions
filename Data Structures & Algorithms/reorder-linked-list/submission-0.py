# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if head is None or head.next is None or head.next.next is None:
            return
 
        # Step 1: To find the middle node
        slow = head
        fast = head.next

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        # Step 2: To invert the second half
        reverse = slow.next
        slow.next = None
        second_half = None
        while reverse is not None:
            nxt = reverse.next
            reverse.next = second_half
            second_half = reverse
            reverse = nxt

        # Step 3: To divide the head into two halves
        # first half is head -> mid_node
        result = head
        count = 0
        first_half = head.next
        while first_half is not None and second_half is not None:
            count += 1
            if count%2 == 0: # even
                result.next = first_half
                first_half = first_half.next
            else: # odd
                result.next = second_half
                second_half = second_half.next
            result = result.next

        if first_half is not None:
            result.next = first_half
        elif second_half is not None:
            result.next = second_half