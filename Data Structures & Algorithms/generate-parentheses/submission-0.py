class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans,arr=[],[]
        def backtrack(openn,close):
            if  len(arr)==2*n :
                ans.append(''.join(arr))
                return
            if openn<n:
                arr.append('(')
                backtrack(openn+1,close)
                arr.pop()
            
            if openn>close:
                arr.append(')')
                backtrack(openn,close+1)
                arr.pop()
                

        backtrack(0,0)
        return ans
            