# ==========================================================
# Problem    : N-Repeated Element in Size 2N Array
# URL        : https://leetcode.com/problems/n-repeated-element-in-size-2n-array/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Hash Table, Pigeonhole Principle
#
# Acceptance : 80.1%
# Likes      : 1867  |  Dislikes: 349
#
# Language   : python
# Runtime    : 0  (beats 100.0%)
# Memory     : 13168000  (beats 36.979200000000006%)
# Submitted  : 1798015866
# Exported   : 2026-12-23 11:30:45 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def repeatedNTimes(self, nums):
        seen = set()
        for i in nums:
            if i in seen:
                return i
            seen.add(i)
        """
        :type nums: List[int]
        :rtype: int
        """
        
