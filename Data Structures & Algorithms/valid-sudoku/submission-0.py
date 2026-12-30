class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        for i in range(n):
            D = {}
            for j in range(n):
                x = board[i][j]
                if x != "." and x in D: return False
                D[x] = 1
        
        for i in range(n):
            D = {}
            for j in range(n):
                x = board[j][i]
                if x != "." and x in D: return False
                D[x] = 1

        for k in range(0, 3, 3):
            L = [{}, {}, {}]
            for i in range(n//3):
                for j in range(n):
                    x = board[i+k][j]
                    if x != "." and x in L[j//3]: return False
                    L[j//3][x] = 1

        return True