
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:

        prev = head
        cur = head.next

        first = -1
        last = -1
        minDistance = float('inf')

        i = 1

        while cur.next:

            isCritical = (
                (prev.val < cur.val and cur.val > cur.next.val) or
                (prev.val > cur.val and cur.val < cur.next.val)
            )

            if isCritical:
                if first == -1:
                    first = i
                else:
                    minDistance = min(minDistance, i - last, i - first)
                    last = i 


            prev = cur
            cur = cur.next
            i += 1

        # Handle fewer than two critical points
        if first == -1:
            return [-1, -1]
        return [minDistance, last - first]
