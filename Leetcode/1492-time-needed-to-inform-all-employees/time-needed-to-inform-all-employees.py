from collections import defaultdict
class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: list[int], informTime: list[int]) -> int:
        children = defaultdict(list)
        for emp, mgr in enumerate(manager):
            if mgr != -1:
                children[mgr].append(emp)

        def dfs(emp):
            # time for emp's whole subtree to be informed
            if informTime[emp] == 0: return 0
            return informTime[emp] + max((dfs(sub) for sub in children[emp]))

        return dfs(headID)