# ==========================================================
# Problem    : Find Words That Can Be Formed by Characters
# URL        : https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Hash Table, String, Counting
#
# Acceptance : 71.9%
# Likes      : 2293  |  Dislikes: 192
#
# Language   : python
# Runtime    : 88  (beats 66.83289999999992%)
# Memory     : 12356000  (beats 92.0793%)
# Submitted  : 1798535287
# Exported   : 2026-12-29 22:06:00 UTC
#
# Hints: Solve the problem for each string in <code>words</code> independently.
#   Now try to think in frequency of letters.
#   Count how many times each character occurs in string <code>chars</code>.
#   To form a string using characters from <code>chars</code>, the frequency of each character in <code>chars</code> must be greater than or equal the frequency of that character in the string to be formed.
# ==========================================================
class Solution(object):
    def countCharacters(self, words, chars):
        counter = 0
        for i in words:
            temp = list(chars)
            for j in i:
                if j in temp:
                    temp.remove(j)
                else:
                    break
            else:
                counter+= len(i)
        return counter
        """
        :type words: List[str]
        :type chars: str
        :rtype: int
        """
        
