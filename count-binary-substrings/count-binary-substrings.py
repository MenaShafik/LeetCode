# ==========================================================
# Problem    : Count Binary Substrings
# URL        : https://leetcode.com/problems/count-binary-substrings/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Two Pointers, String
#
# Acceptance : 70.7%
# Likes      : 4696  |  Dislikes: 987
#
# Language   : python
# Runtime    : 80  (beats 93.67580000000001%)
# Memory     : 14408000  (beats 6.324%)
# Submitted  : 1796548328
# Exported   : 2026-12-06 21:48:20 UTC
#
# Hints: How many valid binary substrings exist in "000111", and how many in "11100"?  What about "00011100"?
# ==========================================================
class Solution(object):
    def countBinarySubstrings(self, s):
        prev_run = 0
        curr_run = 1
        total = 0
        
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                curr_run += 1
            else:
                total += min(prev_run, curr_run)
                prev_run = curr_run
                curr_run = 1
                
        return total + min(prev_run, curr_run)
        """
        :type s: str
        :rtype: int
        """
        
