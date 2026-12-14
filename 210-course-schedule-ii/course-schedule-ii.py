from collections import defaultdict, deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        in_degree = [0] * numCourses
        graph = defaultdict(list)

        for a, b in prerequisites:
            in_degree[a] += 1
            graph[b].append(a)

        nodes = deque(c for c in range(numCourses) if in_degree[c] == 0)
        result = []

        while nodes:
            node = nodes.popleft()
            result.append(node)

            for nei in graph[node]:
                in_degree[nei] -= 1
                if in_degree[nei] == 0:
                    nodes.append(nei)

        return result if len(result) == numCourses else []