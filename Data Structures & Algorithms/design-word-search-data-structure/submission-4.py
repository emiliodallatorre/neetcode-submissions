class WordDictionary:
    container: dict

    def __init__(self):
        self.container = {}

    def addWord(self, word: str) -> None:
        word = word + "$"

        pointer: dict = self.container

        for char in word:
            if char not in pointer:
                pointer[char] = {}
            
            pointer = pointer[char]

    def search(self, word: str) -> bool:
        word = word + "$"

        dq = deque([(self.container, word)])
        found: bool = False

        while dq and not found:
            pointer, w = dq.pop()

            for i, char in enumerate(w):
                if char == ".":
                    for child in pointer.values():
                        dq.append((child, w[i+1:]))
                    break

                if char not in pointer:
                    break

                if i == len(w) - 1: # we completed the word
                    found = True
                
                pointer = pointer[char]
            
        return found