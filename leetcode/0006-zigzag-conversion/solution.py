# 6. Zigzag Conversion — LeetCode (Medium)
# Topics: String
# Link: https://leetcode.com/problems/zigzag-conversion/
# Accepted: 2026-01-06 · Runtime 10 ms · Memory 19.4 MB
# Language: Python3 · Synced by AlgoTide

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        res = ""
        for r in range(numRows):
            increment = 2 * (numRows - 1)
            for i in range(r, len(s), increment):
                res += s[i]
                if r > 0 and r < numRows - 1 and i + increment - 2 * r < len(s):
                    res += s[i + increment - 2 * r]
        return res

# Time: O(n)
# Space: O(n)
