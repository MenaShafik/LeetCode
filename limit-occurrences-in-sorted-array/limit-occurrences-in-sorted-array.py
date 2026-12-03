# ==========================================================
# Problem    : Limit Occurrences in Sorted Array
# URL        : https://leetcode.com/problems/limit-occurrences-in-sorted-array/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Two Pointers
#
# Acceptance : 72.7%
# Likes      : 49  |  Dislikes: 0
#
# Language   : python
# Runtime    : 3  (beats 83.3333%)
# Memory     : 12184000  (beats 60.605999999999995%)
# Submitted  : 1796207289
# Exported   : 2026-12-03 20:20:43 UTC
#
# Hints: Go through the array, maintaining a counter of the number of occurrences of the largest integer so far.
#   If the counter is currently more than <code>k</code>, ignore the current element.
# ==========================================================
class Solution(object):
    def limitOccurrences(self, nums, k):
        result = []
        counter = 0

        for i in range(len(nums)):
            if i == 0 or nums[i] != nums[i-1]:
                counter = 1
            else:
                counter += 1

            if counter <= k:
                result.append(nums[i])

        return result
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        
