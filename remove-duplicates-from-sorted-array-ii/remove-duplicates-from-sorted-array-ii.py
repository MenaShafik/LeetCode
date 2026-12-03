# ==========================================================
# Problem    : Remove Duplicates from Sorted Array II
# URL        : https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/
# Difficulty : Medium
# Category   : Algorithms
# Tags       : Array, Two Pointers
#
# Acceptance : 65.5%
# Likes      : 8584  |  Dislikes: 1540
#
# Language   : python
# Runtime    : 72  (beats 58.53499999999999%)
# Memory     : 14848000  (beats 97.58009999999997%)
# Submitted  : 1796288600
# Exported   : 2026-12-03 20:20:41 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def removeDuplicates(self, nums):
        stack = []

        for i in range(len(nums)):
            if len(stack) < 2 or nums[i] != stack[-2]:
                stack.append(nums[i])

        nums[:] = stack
        return len(nums)
            

        """
        :type nums: List[int]
        :rtype: int
        """
        
