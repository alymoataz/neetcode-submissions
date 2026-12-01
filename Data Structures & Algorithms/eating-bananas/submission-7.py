class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low=1
        high=max(piles)
        k_min=high
        while high>=low:
            mid=(low+high)//2
            k=mid
            t=0
            for pile in piles:
               t+=math.ceil(pile/k)
            if t>h:
                low=mid+1
            else:
                high=mid-1
                k_min=min(k_min,k)


        return k_min
        