class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board or not board[0] or not word:
            return False

        dirX = [1,0,-1,0]
        dirY = [0,1,0,-1]        
        boolBoard = [[False] * len(board[0]) for _ in range(len(board))]

        def exists_(idx: int, x: int, y: int) -> bool:
            if idx == len(word):
                return True

            ans = False
            boolBoard[x][y] = True

            for d in range(0, len(dirX)):
                destX = x + dirX[d]
                destY = y + dirY[d]

                if destX >= 0 and destY >= 0 and destX < len(board) and destY < len(board[0]) and (not boolBoard[destX][destY]) and board[destX][destY] == word[idx]:
                    ans = ans or exists_(idx + 1, destX, destY)

            boolBoard[x][y] = False

            return ans

        for i in range(0, len(board)):
            for j in range(0, len(board[0])):
                if board[i][j] == word[0] and exists_(1, i, j):
                    return True

        return False
