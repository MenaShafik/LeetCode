# ==========================================================
# Problem    : Find Resultant Array After Removing Anagrams
# URL        : https://leetcode.com/problems/find-resultant-array-after-removing-anagrams/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Hash Table, String, Sorting
#
# Acceptance : 70.0%
# Likes      : 1088  |  Dislikes: 238
#
# Language   : python
# Runtime    : 9  (beats 66.11569999999998%)
# Memory     : 12320000  (beats 16.528899999999993%)
# Submitted  : 1796112293
# Exported   : 2026-12-01 22:29:52 UTC
#
# Hints: Instead of removing each repeating anagram, try to find all the strings in words which will not be present in the final answer.
#   For every index i, find the largest index j < i such that words[j] will be present in the final answer.
#   Check if words[i] and words[j] are anagrams. If they are, then it can be confirmed that words[i] will not be present in the final answer.
# ==========================================================
class Solution(object):
    def removeAnagrams(self, words):
        stack = []
        for i in range(len(words)):
            if not stack:
                stack.append(words[i])
            elif sorted(words[i]) != sorted(stack[-1]):
                stack.append(words[i])
        return stack
        """
        :type words: List[str]
        :rtype: List[str]
        """
        
