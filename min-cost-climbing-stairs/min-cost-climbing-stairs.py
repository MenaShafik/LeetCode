# ==========================================================
# Problem    : Min Cost Climbing Stairs
# URL        : https://leetcode.com/problems/min-cost-climbing-stairs/
# Difficulty : Easy
# Category   : Algorithms
# Tags       : Array, Dynamic Programming
#
# Acceptance : 69.0%
# Likes      : 12645  |  Dislikes: 1922
#
# Language   : python
# Runtime    : 2  (beats 91.57900000000001%)
# Memory     : 12192000  (beats 87.5346%)
# Submitted  : 1797671474
# Exported   : 2026-12-19 09:19:11 UTC
#
# Hints: Build an array dp where dp[i] is the minimum cost to climb to the top starting from the ith staircase.
#   Assuming we have n staircase labeled from 0 to n - 1 and assuming the top is n, then dp[n] = 0, marking that if you are at the top, the cost is 0.
#   Now, looping from n - 1 to 0, the dp[i] = cost[i] + min(dp[i + 1], dp[i + 2]). The answer will be the minimum of dp[0] and dp[1]
# ==========================================================
class Solution(object):
    def minCostClimbingStairs(self, cost):
        prev2 = cost[0]
        prev1 = cost[1]

        for i in range(2, len(cost)):
            current = cost[i] + min(prev1, prev2)

            prev2 = prev1
            prev1 = current

        return min(prev1, prev2)

        """
        :type cost: List[int]
        :rtype: int
        """
        
