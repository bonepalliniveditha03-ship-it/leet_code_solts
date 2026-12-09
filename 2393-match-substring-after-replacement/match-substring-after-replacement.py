class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        graph = {}

        for a, b in mappings:
            if a not in graph:
                graph[a] = set()
            graph[a].add(b)

        def check(a, b):
            return a == b or b in graph.get(a, set())

        for i in range(len(s) - len(sub) + 1):
            found = True

            for j in range(len(sub)):
                if not check(sub[j], s[i + j]):
                    found = False
                    break

            if found:
                return True

        return False