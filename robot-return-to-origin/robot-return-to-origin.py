# ==========================================================
# Problem    : Robot Return to Origin
# URL        : https://leetcode.com/problems/robot-return-to-origin/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : String, Simulation
#
# Acceptance : 78.2%
# Likes      : 2848  |  Dislikes: 759
#
# Language   : python
# Runtime    : 1  (beats 96.2406%)
# Memory     : 12264000  (beats 80.82719999999999%)
# Submitted  : 1796461498
# Exported   : 2026-12-06 21:48:22 UTC
#
# Hints: N/A
# ==========================================================
class Solution(object):
    def judgeCircle(self, moves):
        return moves.count('R') == moves.count("L") and moves.count("U") == moves.count("D")
        """
        :type moves: str
        :rtype: bool
        """
        
