class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [0] * n
        for i in range(n):
            parent[i] = i

        def find(node):
            if parent[node] == node:
                return node

            parent[node] = find(parent[node])
            return parent[node]
        
        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA != rootB:
                parent[rootA] = rootB
                return True
            return False

        for u, v in edges:
            rootU = find(u)
            rootV = find(v)

            if union(rootU, rootV):
                n -=1

        return n