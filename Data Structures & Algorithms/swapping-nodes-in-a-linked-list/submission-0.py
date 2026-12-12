
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        length = 0
        curr = head

        while curr:
            length += 1
            curr = curr.next

        first = head
        for _ in range(k - 1):
            first = first.next

        second = head
        for _ in range(length - k):
            second = second.next

        first.val, second.val = second.val, first.val

        return head
