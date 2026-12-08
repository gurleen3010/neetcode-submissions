class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dirX = [0,-1,0,1]
        dirY = [1,0,-1,0]
        numIsland = 0

        def numIslands_(grid: List[List[str]], i: int, j: int) -> None:
            # mark current val = 0
            grid[i][j] = "0"
            
            # traverse surroundings
            for idx in range(0, len(dirX)):
                destX = i + dirX[idx]
                destY = j + dirY[idx]

                if destX >= 0 and destY >= 0 and destX < len(grid) and destY < len(grid[i]) and grid[destX][destY] == "1":
                    numIslands_(grid, destX, destY)
            

        for i in range(0, len(grid)):
            for j in range(0, len(grid[i])):
                if grid[i][j] == "1":
                    numIsland += 1
                    numIslands_(grid, i, j)

        return numIsland