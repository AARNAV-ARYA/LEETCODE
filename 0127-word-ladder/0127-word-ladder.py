class Solution:
    def ladderLength(self, start: str, end: str, words: List[str]) -> int:
        if not end in words:
            return 0 


        words.append(start)

        near = {}


        for word in words:
            for i in range(len(word)):
                pattern = word[:i] + '*' + word[i+1:]

                if pattern not in near :
                    near[pattern] = []
                near[pattern].append(word)

        q = deque([start])
        visited = set([start])

        level = 1

        while q:
            for _ in range(len(q)):
                word = q.popleft()

                if word == end:
                    return level

                for i in range(len(word)):
                    pattern = word[:i] + '*' + word[i+1:]

                    for nearword in near[pattern]:
                        if nearword not in visited:
                            visited.add(nearword)
                            q.append(nearword)

            level += 1

        return 0

