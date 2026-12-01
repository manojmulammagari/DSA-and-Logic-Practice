class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:                         # Line 3: s is "babad" (truthy), so skip
            return ""                     # Line 4

        res = ""                          # Line 6: tracks longest palindrome found so far

        def expand(left: int, right: int) -> str:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1                 # Line 9: expand left
                right += 1                # Line 10: expand right
            return s[left + 1 : right]    # Line 11: slice valid palindrome

        for i in range(len(s)):           # Line 13: i goes 0, 1, 2, 3, 4
            odd = expand(i, i)            # Line 14: odd-length center
            even = expand(i, i + 1)       # Line 15: even-length center
            if len(odd) > len(res):       # Line 16
                res = odd                 # Line 17
            if len(even) > len(res):      # Line 18
                res = even                # Line 19

        return res                        # Line 21