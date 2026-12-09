class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums.sort()
        n=len(nums)
        slow=nums[0]
        fast=nums[nums[0]]
        while fast!=slow:
            fast=nums[nums[fast]]
            slow=nums[slow]
        return fast
        
        