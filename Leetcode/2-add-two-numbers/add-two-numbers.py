# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        n1 = ""
        n2 = ""

        while l1:
            n1 += str(l1.val)
            l1 = l1.next
        
        while l2:
            n2 += str(l2.val)
            l2 = l2.next

        n1 = n1[::-1]
        n2 = n2[::-1]

        summ = str(int(n1) + int(n2))[::-1]
        print(summ)

        dummy = ListNode()
        cur = dummy

        for c in str(summ):
            cur.next = ListNode(int(c))
            cur = cur.next
        
        return dummy.next