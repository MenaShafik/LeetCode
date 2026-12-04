# ==========================================================
# Problem    : First Matching Character From Both Ends
# URL        : https://leetcode.com/problems/first-matching-character-from-both-ends/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Two Pointers, String
#
# Acceptance : 86.2%
# Likes      : 166  |  Dislikes: 8
#
# Language   : python
# Runtime    : 0  (beats 100.0%)
# Memory     : 12196000  (beats 59.375%)
# Submitted  : 1796405602
# Exported   : 2026-12-04 17:39:21 UTC
#
# Hints: Use two pointers
# ==========================================================
class Solution(object):
    def firstMatchingIndex(self, s):
        n= len(s)
        for i in range(len(s)):
            if s[i] == s[n-i-1]:
                return i
        return -1
        """
        :type s: str
        :rtype: int
        """
        
