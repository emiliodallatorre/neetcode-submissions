class Solution:
    movements: list[tuple]
    container: dict

    def __init__(self):
        self.container = {}
        self.movements = [
            (0, 1),
            (1, 0),
            (0, -1),
            (-1, 0),
        ]

    def validNext(self, row, col, acc: dict, board) -> list[tuple]:
        valid: list[tuple] = []

        rows: int = len(board)
        cols: int = len(board[0])

        for movement in self.movements:
            if 0 <= row + movement[0] < rows and 0 <= col + movement[1] < cols:
                nr, nc = row + movement[0], col + movement[1]

                if board[nr][nc] in acc:
                    valid.append((nr, nc))
        
        return valid

    def addWord(self, word: str) -> None:
        pointer: dict = self.container

        for char in word:
            if char not in pointer:
                pointer[char] = {}
            pointer = pointer[char]
        
        pointer["$"] = {}

    def removeWord(self, word: str) -> None:
        pointers: list[dict] = deque([])
        pointer: dict = self.container

        for char in word:
            pointer = pointer[char]
            pointers.append(pointer)
        
        if not "$" in pointer:
            return
        del pointer["$"]

        while pointers:
            p = pointers.pop()
            if "$" not in p and len(p) < 2: # not a terminator, should destroy
                del p

    def bfs(self, board: list[list[str]], row: int, col: int) -> list[str]:
        seen: list[tuple] = [(row, col)]
        results: list[str] = []
        dq = deque([(row, col, board[row][col], self.container[board[row][col]] if board[row][col] in self.container else {}, [(row, col)])])

        while dq:
            row, col, path, pointer, seen = dq.popleft()
            if "$" in pointer: # found the end of a word
                results.append(path)
                self.removeWord(path)

            # add next steps
            validNext = self.validNext(row, col, pointer, board)
            for valid in validNext:
                if valid not in seen:
                    nextChar = board[valid[0]][valid[1]]
                    dq.append((valid[0], valid[1], path + nextChar, pointer[nextChar], [*seen, (row, col)]))

        return results


    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        for word in words:
            self.addWord(word)

        rows: int = len(board)
        cols: int = len(board[0])

        results: list[str] = []

        for row in range(rows):
            for col in range(cols):
                opts = self.bfs(board, row, col)
                
                for opt in opts:
                    results.append(opt)
                    self.removeWord(opt)

        return results
