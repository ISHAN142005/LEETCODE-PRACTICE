class Solution(object):
    def deleteGreatestValue(self, grid):
        for row in grid:
            row.sort()
        total=0
        for colm in range(len(grid[0])-1,-1,-1):
            r_max=0
            for row in range(len(grid)):
                r_max=max(r_max,grid[row][colm])
            total+=r_max
        return total