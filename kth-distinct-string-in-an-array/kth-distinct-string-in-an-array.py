# ==========================================================
# Problem    : Kth Distinct String in an Array
# URL        : https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Hash Table, String, Counting
#
# Acceptance : 83.6%
# Likes      : 1462  |  Dislikes: 58
#
# Language   : python
# Runtime    : 2  (beats 100.0%)
# Memory     : 12340000  (beats 53.600000000000016%)
# Submitted  : 1798620145
# Exported   : 2026-12-30 13:11:09 UTC
#
# Hints: Try 'mapping' the strings to check if they are unique or not.
# ==========================================================
class Solution(object):
    def kthDistinct(self, arr, k):
        my_map = {}

        for char in arr:
            if char in my_map:
                my_map[char] += 1
            else:
                my_map[char] = 1
        counter = 0
        for char in arr:
            if my_map[char] ==1:
                counter+=1
                if counter == k:
                    return char

        return ''
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        
