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

        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        
        minheap = []
        for num, count in freq.items():
            
            heapq.heappush(minheap, (count, num))
            if len(minheap) > k:
                heapq.heappop(minheap)
        
        res = []
        while minheap:
            res.append(heapq.heappop(minheap)[1])
        return res