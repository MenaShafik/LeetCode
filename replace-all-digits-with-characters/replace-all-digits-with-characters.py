# ==========================================================
# Problem    : Replace All Digits with Characters
# URL        : https://leetcode.com/problems/replace-all-digits-with-characters/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : String
#
# Acceptance : 85.9%
# Likes      : 1041  |  Dislikes: 122
#
# Language   : python
# Runtime    : 0  (beats 100.0%)
# Memory     : 12312000  (beats 17.5%)
# Submitted  : 1797151819
# Exported   : 2026-12-13 12:39:33 UTC
#
# Hints: We just need to replace every even positioned character with the character s[i] positions ahead of the character preceding it
#   Get the position of the preceeding character in alphabet then advance it s[i] positions and get the character at that position
# ==========================================================
class Solution(object):
    def replaceDigits(self, s):
        result = ''
        for i in range(len(s)):
            if s[i].isdigit():
                new_char = chr(ord(s[i-1])+ int(s[i]))
                result+= new_char
            else:
                result+= s[i]
        return result
        """
        :type s: str
        :rtype: str
        """
        
