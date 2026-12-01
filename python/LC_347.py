"""
LC 347 - Top K Frequent Elements
Link: https://leetcode.com/problems/top-k-frequent-elements/
Difficulty: Medium
Topics: Heap

Approach:
- Counter로 숫자별 개수를 센 뒤 (숫자, 개수) 리스트를 개수 기준으로 정렬하고, 뒤에서 k개를 꺼냈다.

Time / Space: O(n log n) / O(n)

Edge cases:
- 원소가 하나뿐인 배열 (k = 1)
- 서로 다른 숫자가 전부 k개인 경우

Takeaways:
- Counter로 개수를 세고 개수 기준으로 정렬해 상위 k개를 뽑았다.

Revisit? Y
"""

from typing import *


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # 가장 많이 들어있는 숫자 k 개를 반환한다. 
        # heap 인데 숫자 자체가 아니라 숫자의 개수를 기준으로 Heap 으로 구성 
        # (숫자, 개수) 이렇게 구성하고 '개수' 를 기준으로 정렬 후 뒤에서 k 개 추출 
        from collections import Counter 
        counter = Counter(nums)
        heap = [(k, counter[k]) for k in counter]
        heap.sort(key=lambda x: x[1])
        results = list() 
        for _ in range(k):
            n = heap.pop()
            results.append(n[0])
            
        return results


if __name__ == "__main__":
    cases = [
        (([1,1,1,2,2,3], 2), [1,2]),
        (([1], 1), [1]),
        (([1,2,1,2,1,2,3,1,3,2], 2), [1,2]),
    ]
    for args, expected in cases:
        got = Solution().topKFrequent(*args)
        print("OK " if sorted(got or []) == sorted(expected) else "FAIL", args, got, expected)
