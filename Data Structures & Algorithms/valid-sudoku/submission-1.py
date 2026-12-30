class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        for i in range(n):
            D = set()
            for j in range(n):
                x = board[i][j]
                if x != "." and x in D: return False
                D.add(x)
        
        for i in range(n):
            D = set()
            for j in range(n):
                x = board[j][i]
                if x != "." and x in D: return False
                D.add(x)

        for k in range(0, 3, 3):
            L = [set(), set(), set()]
            for i in range(n//3):
                for j in range(n):
                    x = board[i+k][j]
                    if x != "." and x in L[j//3]: return False
                    L[j//3].add(x)

        return True