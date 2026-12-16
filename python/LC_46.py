"""
LC 46 - Permutations
Link: https://leetcode.com/problems/permutations/
Difficulty: Medium
Topics: Backtracking

Approach:
- 재귀 dfs(지금까지 만든 순열, 남은 숫자 리스트)로 남은 숫자를 하나씩 골라 붙이며 내려간다.
- 호출마다 두 리스트를 새로 만들어 넘기고, 순열 길이가 len(nums)와 같아지면 results에 추가한다.

Time / Space: O(n * n!) / O(n^2)  (n = len(nums), 공간은 출력 제외)

Edge cases:
- n=1 (순열 하나만 반환)

Takeaways:
- 지금까지 만든 순열과 남은 숫자 리스트를 매번 새로 만들어 넘기는 재귀로, 길이가 nums와 같아지면 결과에 추가했다

Revisit? Y
"""

from typing import *

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        results = list() 
        # backtracking 
        def dfs(p, ns): 
            if len(p) == len(nums): 
                results.append(p)
                return 

            for i in range(len(ns)): 
                dfs(p + [ns[i]], ns[:i]+ns[i+1:])

        dfs([], nums)
        return results


if __name__ == "__main__":
    cases = [
        (([1,2,3],), [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]),
        (([0],), [[0]]),
    ]
    for args, expected in cases:
        got = [list(p) for p in Solution().permute(*args) or []]
        print("OK " if sorted(got) == sorted(expected) else "FAIL", got, expected)