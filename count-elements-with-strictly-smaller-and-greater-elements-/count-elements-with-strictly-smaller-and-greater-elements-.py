# ==========================================================
# Problem    : Count Elements With Strictly Smaller and Greater Elements 
# URL        : https://leetcode.com/problems/count-elements-with-strictly-smaller-and-greater-elements/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Sorting, Counting
#
# Acceptance : 60.5%
# Likes      : 734  |  Dislikes: 46
#
# Language   : python
# Runtime    : 0  (beats 100.0%)
# Memory     : 12200000  (beats 41.17649999999999%)
# Submitted  : 1797420702
# Exported   : 2026-12-16 11:36:03 UTC
#
# Hints: All the elements in the array should be counted except for the minimum and maximum elements.
#   If the array has n elements, the answer will be n - count(min(nums)) - count(max(nums))
#   This formula will not work in case the array has all the elements equal, why?
# ==========================================================
class Solution(object):
    def countElements(self, nums):
        counter = 0
        mini = min(nums)
        maxi = max(nums)
        for i in range(len(nums)):
            if nums[i] > mini and nums[i] < maxi:
                counter +=1
        return counter
        """
        :type nums: List[int]
        :rtype: int
        """
        
