# ==========================================================
# Problem    : Sum of Subarray Ranges
# URL        : https://leetcode.com/problems/sum-of-subarray-ranges/
# Difficulty : Medium
# Category   : Algorithms
# Tags       : Array, Stack, Monotonic Stack
#
# Acceptance : 64.0%
# Likes      : 3307  |  Dislikes: 153
#
# Language   : python
# Runtime    : 2299  (beats 16.083999999999996%)
# Memory     : 12188000  (beats 86.71329999999999%)
# Submitted  : 1797757862
# Exported   : 2026-12-20 11:33:13 UTC
#
# Hints: Can you get the max/min of a certain subarray by using the max/min of a smaller subarray within it?
#   Notice that the max of the subarray from index i to j is equal to max of (max of the subarray from index i to j-1) and nums[j].
# ==========================================================
class Solution(object):
    def subArrayRanges(self, nums):
        counter = 0
        for  i in range(len(nums)):
            mini = nums[i]
            maxi = nums[i]
            for j in range(i+1,len(nums)):
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])
                counter += maxi-mini
        return counter
        """
        :type nums: List[int]
        :rtype: int
        """
        
