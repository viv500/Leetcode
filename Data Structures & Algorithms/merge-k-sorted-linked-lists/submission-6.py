# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy
        counter = 0

        minHeap = []

        for l in lists:
            if l:
                heapq.heappush(minHeap, (l.val, counter, l))
                counter += 1

        while minHeap:
            _, _, l = heapq.heappop(minHeap)

            cur.next = l
            cur = cur.next

            counter += 1
            if l.next: heapq.heappush(minHeap, (l.next.val, counter, l.next))

        return dummy.next




