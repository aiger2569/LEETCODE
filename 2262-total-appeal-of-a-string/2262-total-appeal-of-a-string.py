class Solution:
    def appealSum(self, s: str) -> int:
        total = 0
        cur = 0
        last = [-1] * 26
        for i, ch in enumerate(s):
            idx = ord(ch) - ord("a")
            
            cur += i - last[idx]
            total += cur
            last[idx] = i
        return total

        