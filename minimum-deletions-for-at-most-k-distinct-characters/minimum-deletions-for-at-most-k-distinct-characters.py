# ==========================================================
# Problem    : Minimum Deletions for At Most K Distinct Characters
# URL        : https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Hash Table, String, Greedy, Sorting, Counting
#
# Acceptance : 77.8%
# Likes      : 204  |  Dislikes: 9
#
# Language   : python
# Runtime    : 2  (beats 84.6153%)
# Memory     : 12208000  (beats 26.92300000000001%)
# Submitted  : 1797931299
# Exported   : 2026-12-22 09:29:03 UTC
#
# Hints: Compute the frequency of each character in <code>s</code> and collect these into a list <code>counts</code>.
#   Sort <code>counts</code> in ascending order.
#   Let <code>d</code> = (number of distinct characters) – <code>k</code>. If <code>d <= 0</code>, return 0.
#   Otherwise, the minimum deletions is the sum of the first <code>d</code> entries in <code>counts</code> (removing the <code>d</code> least-frequent characters).
# ==========================================================
class Solution(object):
    def minDeletion(self, s, k):
        counter = 0
        my_map = {}
        for char in s:
            if char in my_map:
                my_map[char] += 1
            else:
                my_map[char] = 1
        if len(my_map) <= k:
            return 0

        frequencies = sorted(my_map.values())

        while len(frequencies) > k:
            counter += frequencies[0]
            frequencies.pop(0)

        return counter
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        
