# ==========================================================
# Problem    : Toggle Light Bulbs
# URL        : https://leetcode.com/problems/toggle-light-bulbs/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Hash Table, Sorting, Simulation
#
# Acceptance : 78.4%
# Likes      : 243  |  Dislikes: 11
#
# Language   : python
# Runtime    : 2  (beats 100.0%)
# Memory     : 12216000  (beats 19.10109999999999%)
# Submitted  : 1798275278
# Exported   : 2026-12-26 22:41:46 UTC
#
# Hints: Simulate as described
# ==========================================================
class Solution:
    def toggleLightBulbs(self, bulbs):
        on = set()

        for bulb in bulbs:
            if bulb in on:
                on.remove(bulb)
            else:
                on.add(bulb)

        return sorted(on)

        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        
