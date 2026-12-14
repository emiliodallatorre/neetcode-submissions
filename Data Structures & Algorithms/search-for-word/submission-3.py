DIRECTIONS: list[tuple] = [
    (-1, 0),
    (0, -1),
    (1, 0),
    (0, 1),
]


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows: int = len(board)
        cols: int = len(board[0])

        for col in range(cols):
            for row in range(rows):
                if board[row][col] == word[0]:
                    dq = deque([(col, row, word[1:], [(col, row)])])

                    while dq:
                        c, r, w, visited = dq.pop()

                        if len(w) == 0:
                            return True

                        for direction in DIRECTIONS:
                            nr: int = r + direction[0]
                            nc: int = c + direction[1]

                            if 0 <= nr < rows and 0 <= nc < cols and (nc, nr) not in visited and board[nr][nc] == w[0]:
                                dq.append((nc, nr, w[1:], visited + [(nc, nr)]))

        return False
