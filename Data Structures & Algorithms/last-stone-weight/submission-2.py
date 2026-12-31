import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap=[]
        for num in stones:
            heapq.heappush(heap,-num)

        while len(heap)>1:
            y=heapq.heappop(heap)*-1
            x=heapq.heappop(heap)*-1
            if x==y:
                continue
            heapq.heappush(heap,-(y-x))

        return -heap[0] if heap else 0