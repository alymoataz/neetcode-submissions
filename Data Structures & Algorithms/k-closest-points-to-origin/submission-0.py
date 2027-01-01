class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def euclidean(x,y):
            return math.sqrt(x**2+y**2) #we measure from origin (0,0)

        n=len(points)
        distances=[float('inf')]*n
        for i in range(n):
            distances[i]=euclidean(points[i][0],points[i][1])

        heap=[]

        for i in range(n):
            heapq.heappush(heap,(distances[i],(points[i][0],points[i][1])))

        ans=[]
        for i in range(k):
            ans.append(list(heapq.heappop(heap)[1]))
        return ans

        