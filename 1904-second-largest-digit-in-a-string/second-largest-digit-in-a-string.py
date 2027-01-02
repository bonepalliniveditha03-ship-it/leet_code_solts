class Solution:
    def secondHighest(self, s: str) -> int:
        a = sorted(set(int(i) for i in s if i.isdigit()))
        return a[-2] if len(a) >= 2 else -1