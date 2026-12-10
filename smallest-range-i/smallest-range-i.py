# ==========================================================
# Problem    : Smallest Range I
# URL        : https://leetcode.com/problems/smallest-range-i/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Math
#
# Acceptance : 74.3%
# Likes      : 809  |  Dislikes: 2095
#
# Language   : python
# Runtime    : 1  (beats 92.9577%)
# Memory     : 13044000  (beats 47.1831%)
# Submitted  : 1796893528
# Exported   : 2026-12-10 21:29:13 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def smallestRangeI(self, nums, k):
        return max(0,max(nums) - min(nums) - 2 * k)
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        
