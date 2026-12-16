# ==========================================================
# Problem    : Next Greater Element I
# URL        : https://leetcode.com/problems/next-greater-element-i/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Hash Table, Stack, Monotonic Stack
#
# Acceptance : 77.1%
# Likes      : 10491  |  Dislikes: 1185
#
# Language   : python
# Runtime    : 35  (beats 27.056400000000004%)
# Memory     : 12296000  (beats 89.1476%)
# Submitted  : 1797326082
# Exported   : 2026-12-16 11:36:04 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        ans = []

        for num in nums1:
            index = nums2.index(num)
            greater = -1

            for j in range(index + 1, len(nums2)):
                if nums2[j] > num:
                    greater = nums2[j]
                    break

            ans.append(greater)

        return ans
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        
