# ==========================================================
# Problem    : Consecutive Characters
# URL        : https://leetcode.com/problems/consecutive-characters/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : String
#
# Acceptance : 60.5%
# Likes      : 1876  |  Dislikes: 35
#
# Language   : python
# Runtime    : 9  (beats 58.1731%)
# Memory     : 12388000  (beats 20.67309999999999%)
# Submitted  : 1798102418
# Exported   : 2026-12-24 11:14:40 UTC
#
# Hints: Keep an array power where power[i] is the maximum power of the i-th character.
#   The answer is max(power[i]).
# ==========================================================
class Solution(object):
    def maxPower(self, s):
        count=1
        maximum=1
        for i in range(1,len(s)):
            if s[i]==s[i-1]:
                count+=1
            else:
                count=1
            maximum=max(maximum,count)
        return maximum
        """
        :type s: str
        :rtype: int
        """
        
