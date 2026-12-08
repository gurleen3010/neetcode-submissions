class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dirX = [0,-1,0,1]
        dirY = [1,0,-1,0]

        def numIslands_(grid: List[List[int]], i: int, j: int) -> int:
            # mark current val = 0
            grid[i][j] = 0
            
            count = 1
            # traverse surroundings
            for idx in range(0, len(dirX)):
                destX = i + dirX[idx]
                destY = j + dirY[idx]

                if destX >= 0 and destY >= 0 and destX < len(grid) and destY < len(grid[i]) and grid[destX][destY] == 1:
                    count += numIslands_(grid, destX, destY)
            
            return count

        maxIslandArea = 0
        for i in range(0, len(grid)):
            for j in range(0, len(grid[i])):
                if grid[i][j] == 1:
                    area = numIslands_(grid, i, j)
                    maxIslandArea = max(maxIslandArea, area)

        return maxIslandArea