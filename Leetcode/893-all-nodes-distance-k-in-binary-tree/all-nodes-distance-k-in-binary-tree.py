# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

from collections import deque
class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parents = {}
        q = deque([root])
        while q:
            node = q.popleft()
            if node.left:
                parents[node.left] = node
                q.append(node.left)
            
            if node.right:
                parents[node.right] = node
                q.append(node.right)

        q = deque([target])
        seen = set()
        seen.add(target)
        result = []
        for i in range(k + 1):
            for _ in range(len(q)):
                node = q.popleft()
                if node.val in seen: continue
                seen.add(node.val)

                if i == k: result.append(node.val)

                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
                if node in parents: q.append(parents[node])


        return result


            