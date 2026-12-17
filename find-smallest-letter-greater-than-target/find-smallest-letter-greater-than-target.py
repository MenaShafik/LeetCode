# ==========================================================
# Problem    : Find Smallest Letter Greater Than Target
# URL        : https://leetcode.com/problems/find-smallest-letter-greater-than-target/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Binary Search
#
# Acceptance : 60.0%
# Likes      : 5268  |  Dislikes: 2237
#
# Language   : python
# Runtime    : 0  (beats 100.0%)
# Memory     : 13764000  (beats 8.771899999999992%)
# Submitted  : 1797498254
# Exported   : 2026-12-17 09:11:43 UTC
#
# Hints: Try to find whether each of 26 next letters are in the given string array.
# ==========================================================
class Solution(object):
    def nextGreatestLetter(self, letters, target):
        for i in range(len(letters)):
            if letters[i] > target:
                return letters[i]
        return letters[0]

        """
        :type letters: List[str]
        :type target: str
        :rtype: str
        """
        
