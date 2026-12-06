class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        rank = [0] * n

        def find(a):
            while a != parent[a]:
                parent[a] = parent[parent[a]]
                a = parent[a]

            return a

        def union(a, b):
            pa, pb = find(a), find(b)
            if pa == pb: return False

            if rank[pa] < rank[pb]:
                pa, pb = pb, pa

            parent[pb] = pa
            if rank[pa] == rank[pb]:
                rank[pa] += 1

            return True

        components = n
        for u,v in edges:
            if union(u, v): components -= 1

        return components


            

