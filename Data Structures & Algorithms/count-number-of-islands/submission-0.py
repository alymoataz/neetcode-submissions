class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        c=0
        def sink(i,j):
            if i >= rows or i<0 or j < 0 or j>=cols:
                return
            if grid[i][j]!="1":
                return 
            grid[i][j]="0"
            sink(i-1,j)
            sink(i+1,j)
            sink(i,j+1)
            sink(i,j-1)
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]=="1":
                    c+=1
                    sink(i,j)
        return c