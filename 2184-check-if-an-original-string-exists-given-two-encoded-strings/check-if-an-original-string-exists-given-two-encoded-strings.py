class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        from functools import lru_cache

        n = len(s1)
        m = len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):

            if i == n and j == m:
                return diff == 0

            # Process numbers in s1
            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            # Process numbers in s2
            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            # s1 has extra unmatched characters
            if diff > 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            # s2 has extra unmatched characters
            elif diff < 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            # Both characters must match
            else:
                if i < n and j < m:
                    if s1[i].isalpha() and s2[j].isalpha():
                        if s1[i] == s2[j]:
                            return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)