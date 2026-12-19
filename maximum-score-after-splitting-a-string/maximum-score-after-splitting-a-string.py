# ==========================================================
# Problem    : Maximum Score After Splitting a String
# URL        : https://leetcode.com/problems/maximum-score-after-splitting-a-string/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : String, Prefix Sum
#
# Acceptance : 65.1%
# Likes      : 2223  |  Dislikes: 92
#
# Language   : python
# Runtime    : 5  (beats 33.057800000000015%)
# Memory     : 12068000  (beats 80.1653%)
# Submitted  : 1797614216
# Exported   : 2026-12-19 09:19:13 UTC
#
# Hints: Precompute a prefix sum of ones ('1').
#   Iterate from left to right counting the number of zeros ('0'), then use the precomputed prefix sum for counting ones ('1'). Update the answer.
# ==========================================================
class Solution(object):
    def maxScore(self, s):
        maxi = 0

        for i in range(1,len(s)):
            left = s[:i]
            right = s[i:]
            counter = 0 
            counter+= left.count("0")
            counter+= right.count("1")
            maxi = max(maxi,counter)
        return maxi

        """
        :type s: str
        :rtype: int
        """
        
