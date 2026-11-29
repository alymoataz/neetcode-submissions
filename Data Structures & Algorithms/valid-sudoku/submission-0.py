class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9): #validate rows
            seen=set()
            for j in range(9):
                item=board[i][j]
                if item=='.':
                    continue
                if item in seen:
                    return False
                seen.add(item)

        for i in range(9): #validate columns
            seen=set()
            for j in range(9):
                item=board[j][i]
                if item=='.':
                    continue
                if item in seen:
                    return False
                seen.add(item)
        starts=[(0,0),(0,3),(0,6),(3,0),(3,3),(3,6),(6,0),(6,3),(6,6)]

        for i,j in starts: #validate 3x3 boxes
            seen=set()
            for row in range(i,i+3):
                for col in range(j,j+3):
                    item=board[row][col]
                    if item=='.':
                        continue
                    if item in seen:
                        return False
                    seen.add(item)
        return True
        

        