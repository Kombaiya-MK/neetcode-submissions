
class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:

        curr = head.next
        dummy = ListNode(0)
        runningSum = 0
        tail = dummy

        while curr:
            if curr.val == 0:
                tail.next = ListNode(runningSum)
                tail = tail.next
                runningSum = 0
            else:
                runningSum += curr.val

            curr = curr.next

        tail.next = None

        return dummy.next
