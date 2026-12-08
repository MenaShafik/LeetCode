# ==========================================================
# Problem    : Longest Continuous Increasing Subsequence
# URL        : https://leetcode.com/problems/longest-continuous-increasing-subsequence/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array
#
# Acceptance : 52.7%
# Likes      : 2512  |  Dislikes: 197
#
# Language   : python
# Runtime    : 2  (beats 86.3158%)
# Memory     : 13156000  (beats 29.210500000000007%)
# Submitted  : 1796637933
# Exported   : 2026-12-08 22:03:32 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def findLengthOfLCIS(self, nums):
        counter = 1
        maxi = 1
        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]:
                counter+=1
            else:
                counter = 1
            maxi = max(maxi,counter)
        return maxi
        """
        :type nums: List[int]
        :rtype: int
        """
        
