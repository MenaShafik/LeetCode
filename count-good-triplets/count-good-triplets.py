# ==========================================================
# Problem    : Count Good Triplets
# URL        : https://leetcode.com/problems/count-good-triplets/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Enumeration
#
# Acceptance : 85.6%
# Likes      : 1235  |  Dislikes: 1252
#
# Language   : python
# Runtime    : 193  (beats 100.0%)
# Memory     : 12092000  (beats 75.862%)
# Submitted  : 1796808183
# Exported   : 2026-12-09 22:16:13 UTC
#
# Hints: Notice that the constraints are small enough for a brute force solution to pass.
#   Loop through all triplets, and count the ones that are good.
# ==========================================================
class Solution(object):
    def countGoodTriplets(self, arr, a, b, c):
        counter = 0
        n = len(arr)
        for i in range(n):
            for j in range(i + 1, n):
                if abs(arr[i] - arr[j]) <= a:
                    for k in range(j + 1, n):
                        if abs(arr[j] - arr[k]) <= b and abs(arr[i] - arr[k]) <= c:
                            counter += 1
        return counter
                        
        """
        :type arr: List[int]
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        
