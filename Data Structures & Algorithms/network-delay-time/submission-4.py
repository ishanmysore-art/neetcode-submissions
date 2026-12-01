class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # use dijkstra's algorithm for this -- this is essentially just breadth first search with a minheap instead of a queue
        # first we need to create a graph with the nodes, neighbors, and weights
        edges = defaultdict(list)
        for u, v, w in times:
            edges[u].append((v, w))
        
        # now is the time when we need to store the minheap, as well as the min time and the set of visited nodes. to the minheap, add (0, k) because it takes 0 seconds for the signal to reach the starting node k
        minheap = [(0, k)]
        t = 0
        visited = set()

        # now we keep looping through the minheap while it's not empty. then we pop the weight w1 and node n1 from the minheap. first check if we've already visited n1, if we have, continue, if not, add this node to the set of visited nodes. then loop through all the edges of n1 and for each edge we haven't visited yet, add that edge and w1+w2 to the queue. also set time to be w1.

        while minheap:
            w1, n1 = heapq.heappop(minheap)
            if n1 in visited:
                continue
            visited.add(n1)
            t = w1
            for n2, w2 in edges[n1]:
                if n2 not in visited:
                    heapq.heappush(minheap, (w1+w2, n2))
        
        return t if len(visited) == n else -1
