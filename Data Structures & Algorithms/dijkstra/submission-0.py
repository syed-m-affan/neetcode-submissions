import heapq
class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        graph = {}
        for u, v, w in edges:
            graph.setdefault(u, []).append((v, w))
        result = {}
        hq = [(0, src)]
        while hq:
            dist, node = heapq.heappop(hq)
            if node in result:
                continue
            result[node] = dist
            for neighbor, weight in graph.get(node, []):
                heapq.heappush(hq, (weight + dist, neighbor))
        for i in range(n):
            if i not in result:
                result[i] = -1
        return result 