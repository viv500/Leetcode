# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        if not head.next: return True # empty or only 1 node

        slow = head
        fast = head.next

        # 1. finding middle. for even slow stops at end of left
        # for odd, slow stops at the middle element
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
        # slow is end of left list or the middle node
        cur, prev = slow.next, None
        slow.next = None
        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        # prev now stores the start of the reversed list
        left, right = head, prev

        # 3. comparing
        while left and right:
            if left.val != right.val: return False

            left = left.next
            right = right.next

        return True