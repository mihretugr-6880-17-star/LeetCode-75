# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        if not head:
            return 0

        if not head.next:
            return head.val

        if not head.next.next:
            return head.val + head.next.val

        speed1 = head
        speed2 = head

        while speed2 and speed2.next:
            speed1 = speed1.next
            speed2 = speed2.next.next

        previous = None
        current = speed1

        while current:
            next_node = current.next
            current.next = previous 
            previous = current
            current = next_node

        first = head
        second = previous
        max_sum = first.val + second.val
        first = first.next
        second = second.next

        while second:
            twin_sum = first.val + second.val
            if twin_sum > max_sum:
                max_sum = twin_sum
            first = first.next
            second = second.next

        return max_sum
