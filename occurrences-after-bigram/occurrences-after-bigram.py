# ==========================================================
# Problem    : Occurrences After Bigram
# URL        : https://leetcode.com/problems/occurrences-after-bigram/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : String
#
# Acceptance : 64.2%
# Likes      : 537  |  Dislikes: 371
#
# Language   : python
# Runtime    : 0  (beats 100.0%)
# Memory     : 12152000  (beats 46.3768%)
# Submitted  : 1797284979
# Exported   : 2026-12-14 22:19:55 UTC
#
# Hints: Split the string into words, then look at adjacent triples of words.
# ==========================================================
class Solution(object):
    def findOcurrences(self, text, first, second):
        words = text.split()
        stack = []

        for i in range(len(words) - 2):
            if words[i] == first and words[i+1] == second:
                stack.append(words[i+2])

        return stack
        """
        :type text: str
        :type first: str
        :type second: str
        :rtype: List[str]
        """
        
