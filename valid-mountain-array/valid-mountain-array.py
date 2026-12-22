# ==========================================================
# Problem    : Valid Mountain Array
# URL        : https://leetcode.com/problems/valid-mountain-array/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array
#
# Acceptance : 36.0%
# Likes      : 3230  |  Dislikes: 213
#
# Language   : python
# Runtime    : 157  (beats 67.49199999999996%)
# Memory     : 13208000  (beats 94.4272%)
# Submitted  : 1797844225
# Exported   : 2026-12-22 09:29:05 UTC
#
# Hints: It's very easy to keep track of a monotonically increasing or decreasing ordering of elements. You just need to be able to determine the start of the valley in the mountain and from that point onwards, it should be a valley i.e. no mini-hills after that. Use this information in regards to the values in the array and you will be able to come up with a straightforward solution.
# ==========================================================
class Solution(object):
    def validMountainArray(self, arr):
        left = 0
        right = len(arr) - 1

        if len(arr) < 3:
            return False

        while left < right:
            if arr[left] < arr[left + 1]:
                left += 1
            else:
                break

        while right > left:
            if arr[right] < arr[right - 1]:
                right -= 1
            else:
                break

        return left == right and left != 0 and right != len(arr) - 1

        """
        :type arr: List[int]
        :rtype: bool
        """
        
