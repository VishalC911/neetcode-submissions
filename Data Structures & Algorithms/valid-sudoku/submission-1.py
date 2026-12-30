
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #each row has unique numbers
        for row in range(9):
            seen = set()
            for i in range(9):
                if board[row][i] == ".":
                    continue
                if board[row][i] in seen:
                    return False
                seen.add(board[row][i])
        #each col has unique numbers
        for col in range(9):
            seen = set()
            for i in range(9):
                if board[i][col] == ".":
                    continue
                if board[i][col] in seen:
                    return False
                seen.add(board[i][col])
        #each 3x3 sqaure is unique
        for square in range(9):
            #square is each square
            seen = set()
            #go thru each element in each square
            for i in range(3):
                for j in range(3):
                    #find the position where we are and check it with all of the others
                    row = (square//3)*3+i
                    col = (square%3)*3+j
                    if board[row][col] == ".":
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])
        return True
            


        