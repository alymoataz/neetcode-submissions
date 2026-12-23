class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n=len(nums)
        ans,arr=[],[]
        
        def backtrack(i,curr_sum):
            if curr_sum==target:
                ans.append(arr[:])
                return
            elif curr_sum>target or i ==n:
                return
            
            backtrack(i+1,curr_sum)
            arr.append(nums[i])
            backtrack(i,curr_sum+nums[i])
            arr.pop()

        backtrack(0,0)
        return ans