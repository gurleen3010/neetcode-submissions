class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dirX = [1, 0, -1, 0]
        dirY = [0, 1, 0, -1]
        queue = []
        m, n = len(grid), len(grid[0])

        for i in range(0, len(grid)):
            for j in range(0, len(grid[i])):
                if grid[i][j] == 2:
                    queue.append(i * n + j)


        level = 0
        while len(queue) > 0:
            nodes = len(queue)

            while nodes > 0:
                node = queue.pop(0)

                i = node // n   # row
                j = node % n    # col

                for idx in range(0, len(dirX)):
                    destX = i + dirX[idx]
                    destY = j + dirY[idx]

                    if destX >= 0 and destY >= 0 and destX < m and destY < n and grid[destX][destY] == 1:
                        grid[destX][destY] = 2
                        queue.append(destX * n + destY)

                nodes -= 1

            level += 1


        for i in range(0, len(grid)):
            for j in range(0, len(grid[i])):
                if grid[i][j] == 1:
                    return -1

        return max(0, level - 1)
