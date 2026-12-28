"""
LC 213 - House Robber II
Link: https://leetcode.com/problems/house-robber-ii/
Difficulty: Medium
Topics: DP

Approach:
- 첫 집과 마지막 집은 함께 털 수 없으므로 첫 집을 뺀 배열과 마지막 집을 뺀 배열로 나눔
- 각각 House Robber I 방식의 DP(dp[i] = max(dp[i-2] + houses[i], dp[i-1]))로 구해 큰 값을 반환

Time / Space: O(n) / O(n)

Edge cases:
- 집이 1개면 nums[0] 반환
- 집이 2개면 max(nums[0], nums[1]) 반환 (한 집을 빼면 길이가 1이라 dp[1] 접근 시 IndexError)

Takeaways:
- 첫 집을 뺀 경우와 마지막 집을 뺀 경우로 나눠 각각 DP로 구하고 큰 값을 골랐다

Revisit? N
"""

from typing import *


class Solution:
    def rob(self, nums: list[int]) -> int:
        # 인접한 두 집은 연속으로 털지 못함. 
        # 리스트 안에 있는 집은 원형으로 위치하고 있음 -> 첫 번째 집과 마지막 집은 인접한 집임 
        total = 0 

        # i번째 집을 털 것인가 ? 
        # Y -> i-2번째 집까지 털었을 때 돈에 i 번째 집 돈을 더한다. 
        # N -> i-1번째 집까지 턴 돈을 유지한다. 

        # 원형이다 -> 첫 집과 마지막 집 중 하나는 털지 못한다. 
        # 일반 DP (tabulation) 에 첫 집을 뺀 nums, 마지막 집을 뺀 nums 를 각각 구해서 max 처리 

        
        if len(nums) == 1: 
            return nums[0]
        elif len(nums) == 2: 
            return max(nums[0], nums[1])


        def sub_rob(houses): 
            n = len(houses)
            dp = [0 for _ in range(n)]
            dp[0] = houses[0]
            dp[1] = max(houses[0], houses[1])

            for i in range(2, n):
                dp[i] = max(dp[i-2] + houses[i], dp[i-1])

            return dp[-1]


        return max(sub_rob(nums[1:]), sub_rob(nums[:-1]))


if __name__ == "__main__":
    cases = [
        ([2, 3, 2], 3),
        ([1, 2, 3, 1], 4),
        ([1, 2, 3], 3),
    ]
    for nums, expected in cases:
        result = Solution().rob(nums)
        print("OK" if result == expected else "FAIL", nums, result, expected)
