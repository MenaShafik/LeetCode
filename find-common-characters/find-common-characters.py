# ==========================================================
# Problem    : Find Common Characters
# URL        : https://leetcode.com/problems/find-common-characters/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Hash Table, String
#
# Acceptance : 74.9%
# Likes      : 4595  |  Dislikes: 441
#
# Language   : python
# Runtime    : 5  (beats 96.9697%)
# Memory     : 12352000  (beats 30.681900000000002%)
# Submitted  : 1798362058
# Exported   : 2026-12-27 12:12:52 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def commonChars(self, words):

        result = []
        
        for char in set(words[0]):
            min_count = min(word.count(char) for word in words)
            result.extend([char] * min_count)
            
        return result
            
        """
        :type words: List[str]
        :rtype: List[str]
        """
        
