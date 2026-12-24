class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ans, arr = [], []
        n = len(candidates)

        def backtrack(start: int, curr_sum: int):
            if curr_sum == target:
                ans.append(arr[:])
                return

            for i in range(start, n):
            
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
               
                if curr_sum + candidates[i] > target:
                    break

                arr.append(candidates[i])
                backtrack(i + 1, curr_sum + candidates[i])
                arr.pop()

        backtrack(0, 0)
        return ans