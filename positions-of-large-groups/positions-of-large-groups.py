# ==========================================================
# Problem    : Positions of Large Groups
# URL        : https://leetcode.com/problems/positions-of-large-groups/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : String
#
# Acceptance : 54.6%
# Likes      : 941  |  Dislikes: 127
#
# Language   : python
# Runtime    : 0  (beats 100.0%)
# Memory     : 12272000  (beats 34.285700000000006%)
# Submitted  : 1797065771
# Exported   : 2026-12-12 09:01:02 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def largeGroupPositions(self, s):
        result = []
        counter = 1
        start = 0
        for i in range(1,len(s)):
            if s[i] == s[i-1]:
                counter+=1
            else:
                if counter >= 3:
                    result.append([start,i-1])
                counter = 1
                start = i
        if counter >= 3:
            result.append([start,len(s)-1])
        return result

        
        """
        :type s: str
        :rtype: List[List[int]]
        """
        
