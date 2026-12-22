class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        ans,arr=[],[]
        def backtrack():
            if len(arr)==n:
                ans.append(arr[:])
                return
            
            for num in nums:
                if num not in arr:
                    arr.append(num)
                    backtrack()
                    arr.pop()

        backtrack()
        return ans
            
