# ==========================================================
# Problem    : Minimum Average Difference
# URL        : https://leetcode.com/problems/minimum-average-difference/
# Difficulty : Medium
# Category   : Algorithms
# Tags       : Array, Prefix Sum
#
# Acceptance : 52.1%
# Likes      : 1793  |  Dislikes: 195
#
# Language   : python
# Runtime    : 52  (beats 100.0%)
# Memory     : 33252000  (beats 9.523900000000012%)
# Submitted  : 1796722686
# Exported   : 2026-12-08 22:03:31 UTC
#
# Hints: How can we use precalculation to efficiently calculate the average difference at an index?
#   Create a prefix and/or suffix sum array.
# ==========================================================
import numpy as np
class Solution(object):
    def minimumAverageDifference(self, nums):
        
        left = np.cumsum(nums)
        k = np.arange(1, len(nums) + 1)  # how many numbers are on the left
        right = (left[-1] - left) // np.maximum(len(nums) - k, 1)
        return int(np.abs(left // k - right).argmin())

        """
        :type nums: List[int]
        :rtype: int
        """
        
