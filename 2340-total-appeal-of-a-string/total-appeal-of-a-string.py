class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        total = 0
        curr = 0

        for i in range(len(s)):
            ch = ord(s[i]) - ord('a')

            curr += i - last[ch]
            total += curr

            last[ch] = i

        return total