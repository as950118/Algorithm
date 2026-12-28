class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        memo = [0] * (n+1)
        i = 2
        while i < n+1:
            memo[i] = min(memo[i-1]+ cost[i-1], memo[i-2] + cost[i-2])
            i += 1
        return memo[n]