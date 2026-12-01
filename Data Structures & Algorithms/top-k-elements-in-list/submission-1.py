class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build frequency map
        # use a minheap for this problem
        # store set of visited nodes so far
        # for each number:
            # push (freq, num) to the heap
            # add number to visited
            # if the heap size exceeds k, pop the min element
        # build up the results into an array

        freq = {}
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        
        minheap = []
        visited = set()
        for num in nums:
            if num in visited:
                continue
            visited.add(num)
            heapq.heappush(minheap, (freq[num], num))
            if len(minheap) > k:
                heapq.heappop(minheap)
        
        res = []
        while minheap:
            res.append(heapq.heappop(minheap)[1])
        return res