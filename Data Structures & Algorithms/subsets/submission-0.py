class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        arr=[]
        n=len(nums)
        def backtrack(i):
            if i==n:
                ans.append(arr[:])
                return
            backtrack(i+1)

            arr.append(nums[i])
            backtrack(i+1)
            arr.pop()
            


        
        backtrack(0)
        return ans



        