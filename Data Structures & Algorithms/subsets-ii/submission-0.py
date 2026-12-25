class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        nums.sort()
        arr,res=[],[]
        def backtrack(i):
            if i == n:
                res.append(arr[:])
                return
            arr.append(nums[i])
            backtrack(i+1)
            arr.pop()

            while i+1<n and nums[i]==nums[i+1]:
                i+=1
            backtrack(i+1)

            
        
        backtrack(0)
        return res