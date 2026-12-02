class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n=len(nums)
        l,r=0,n-1
        m=0
        while l<r:
            mid=(l+r)//2
            if nums[mid]>nums[r]:
                l=mid+1
            else:
                r=mid
        m=r
        if m==0:
            l,r=0,n-1
        elif target>=nums[0] and target<=nums[m-1]:
            l,r=0,m-1
        else:
            l,r=m,n-1
        while l<=r:
            mid=(l+r)//2
            if nums[mid]==target:
                return mid
            elif target>nums[mid]:
                l=mid+1
            else:
                r=mid-1
        return -1
