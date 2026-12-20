class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # list of int, unrepeating, no on diag

        def validate(board: list[int]) -> bool:
            lr, lc = len(board) - 1, board[-1]
            
            if len(board) > 1:
                for i in range(len(board) - 1):
                    diag: set = set()
                    dist: int = lr - i

                    diag.add(lc + dist)
                    diag.add(lc - dist)

                    pos: int = board[i]

                    if pos in diag:
                        return False

            return True

        solutions: list[int] = []

        def backtrack(board: list[int]) -> list[int] | None:
            for i in range(n):
                if i not in board:
                    board.append(i)

                    if validate(board):
                        if len(board) == n:
                            solutions.append(board.copy())

                        backtrack(board)

                    board.pop()

        backtrack([])

        representations: list[list[str]] = []

        for sol in solutions:
            representation: list[str] = []

            for row in sol:
                row_representation: str = ""
                for col in range(n):
                    if col != row:
                        row_representation += "."
                    else:
                        row_representation += "Q"
                
                representation.append(row_representation)
            representations.append(representation)
        
        return representations