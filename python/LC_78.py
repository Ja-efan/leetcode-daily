"""
LC 78 - Subsets
Link: https://leetcode.com/problems/subsets/
Difficulty: Medium
Topics: Backtracking

Approach:
- itertools.combinations로 크기 1..n-1 조합을 만들어 이어 붙이고, 빈 집합과 전체 집합은 따로 넣는다.
- (복습, SolutionRevisit) 원소마다 넣는다/안 넣는다로 갈라 재귀하고, next_index가 len(nums)에 도달했을 때만 결과에 추가한다.

Time / Space:
- Solution: O(n * 2^n) / O(n * 2^n) (보조 공간은 O(n))
- SolutionRevisit: O(n * 2^n) / O(n * 2^n) (보조 공간은 O(n^2), 호출마다 새 리스트를 만든다)

Edge cases:
- n=1 (range(1, n)이 비어 빈 집합과 전체 집합만 반환)
- 빈 부분집합 포함

Takeaways:
- itertools.combinations로 크기별 조합을 만들어 모든 부분집합을 구했다.
- (복습) 원소마다 넣는다/안 넣는다로 갈라 재귀하고, 모든 원소를 정한 시점에만 결과에 추가했다.

Revisit? Y
"""

from typing import *


from itertools import combinations
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        results = list() 
        results.append([])
        results.append(nums)
        for i in range(1, n):
            comb = combinations(nums, i)
            
            results.extend(comb)
        
        # print(results)
        return results


class SolutionRevisit:
    def subsets(self, nums: List[int]) -> List[List[int]]: 
        # backtraking 
        # n 개의 원소가 있을 때 각 원소를 넣는다/안넣는다 로 구분하면 총 2^n개의 부분집합이 만들어짐 
        # 만들어진 조합을 결과 리스트에 추가하는 기준은 ?
        results = list() 
        def backtrack(subset, next_index):  # 지금까지의 조합, 다음 원소 인덱스 
            if next_index == len(nums):
                results.append(subset)  # 다음 원소 넣지 않는 경우 
                return

            backtrack(subset+[nums[next_index]], next_index + 1)
            backtrack(subset, next_index + 1)

        backtrack([], 0)
        return results


if __name__ == "__main__":
    cases = [
        (([1,2,3],), [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]),
        (([0],), [[],[0]]),
    ]
    for args, expected in cases:
        # got = Solution().subsets(*args)
        got = SolutionRevisit().subsets(*args)
        print("OK " if sorted(map(sorted, got or [])) == sorted(map(sorted, expected)) else "FAIL", got, expected)

