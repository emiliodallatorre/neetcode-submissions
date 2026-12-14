import string

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        adjacency: dict[str, list[str]] = defaultdict(list)
        wordList = set(wordList)

        if endWord not in wordList:
            return 0

        for word in wordList.union(set([beginWord])):
            for i in range(len(word)):
                wordAsList: list[str] = list(word)

                for c in string.ascii_lowercase:
                   wordAsList[i] = c
                   newWord: str = "".join(wordAsList)
                   if newWord in wordList and newWord != word:
                    adjacency[word].append(newWord)

        dq = deque([(beginWord, 1)])
        shortest: int = 0
        visited: set = {beginWord}

        while dq:
            word, pathlen = dq.popleft()

            if word == endWord:
                if shortest == 0 or pathlen < shortest:
                    shortest = pathlen
                    break
            else:
                for neighbor in adjacency[word]:
                    if neighbor not in visited:
                        dq.append((neighbor, pathlen + 1))
                        visited.add(neighbor)
        
        return shortest
