# ==========================================================
# Problem    : Reformat The String
# URL        : https://leetcode.com/problems/reformat-the-string/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : String
#
# Acceptance : 52.3%
# Likes      : 629  |  Dislikes: 110
#
# Language   : python
# Runtime    : 10  (beats 80.0%)
# Memory     : 12184000  (beats 80.0%)
# Submitted  : 1798448271
# Exported   : 2026-12-28 20:22:06 UTC
#
# Hints: Count the number of letters and digits in the string. if cntLetters - cntDigits has any of the values [-1, 0, 1] we have an answer, otherwise we don't have any answer.
#   Build the string anyway as you wish. Keep in mind that you need to start with the type that has more characters if cntLetters ≠ cntDigits.
# ==========================================================
class Solution(object):
    def reformat(self, s):
        letters = [c for c in s if c.isalpha()]
        digits = [c for c in s if c.isdigit()]

        if abs(len(digits) - len(letters)) > 1:
            return ""

        if len(digits) > len(letters):
            digits, letters = letters, digits

        result = []

        for i in range(len(letters)):
            result.append(letters[i])
            if i < len(digits):
                result.append(digits[i])

        return ''.join(result)
            
        """
        :type s: str
        :rtype: str
        """
        
