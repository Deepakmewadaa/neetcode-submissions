class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(len(board)):
            h = {}
            for j in range(len(board[0])):
                if board[i][j] != "." :
                    if board[i][j] in h:
                        return False
                    else:
                        h[board[i][j]] = 1
        for i in range(len(board)):
            h = {}
            for j in range(len(board[0])):
                if board[j][i] != "." :
                    if board[j][i] in h:
                        return False
                    else:
                        h[board[j][i]] = 1
        for i in range(0, len(board), 3):
            for j in range(0, len(board[0]), 3):
                h = {}
                for l in range(3):
                    for m in range(3):
                        if board[l+i][m+j] != "." :
                            if board[l+i][m+j] in h:
                                return False
                            else:
                                h[board[l+i][m+j]] = 1

        return True