"""
LC 198 - House Robber
Link: https://leetcode.com/problems/house-robber/
Difficulty: Medium
Topics: DP

Approach:
- DP: i번째 집을 터는 경우(dp[i-2] + nums[i])와 안 터는 경우(dp[i-1]) 중 큰 값을 저장

Time / Space: O(n) / O(n)

Edge cases:
- 집이 1개면 바로 nums[0] 반환 (dp[1] 접근 방지)

Takeaways:
- i번째까지의 최댓값을 dp[i] = max(dp[i-2] + nums[i], dp[i-1]) 로 채웠다

Revisit? N
"""

from typing import *


class Solution:
    def rob(self, nums: list[int]) -> int:
        
        # dp[i] = max(dp[i-2] + nums[i], dp[i-1])
        
        # max_money = 0
        n = len(nums)
        if n == 1: 
            return nums[0]
        dp = [0 for _ in range(n)]
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        
        for i in range(2, n):
            dp[i] = max(dp[i-2] + nums[i], dp[i-1])
        
        return dp[n-1]
            
        


if __name__ == "__main__":
    cases = [(([1,2,3,1],), 4), (([2,7,9,3,1],), 12)]
    for args, expected in cases:
        got = Solution().rob(*args)
        print(("OK " if got == expected else "FAIL "), args, got, expected)
