"""
LC 703 - Kth Largest Element in a Stream
Link: https://leetcode.com/problems/kth-largest-element-in-a-stream/
Difficulty: Easy
Topics: Heap

Approach:
- nums를 정렬해 상위 k개만 남긴다. 오름차순 리스트라 그대로 최소 힙으로 쓴다.
- add마다 heappush 하고, 크기가 k를 넘으면 heappop으로 최솟값을 뺀 뒤 루트(nums[0])를 반환한다.

Time / Space: O(n log n + m log k) / O(k)  (n: 초기 길이, m: add 호출 횟수, add 1회는 O(log k))

Edge cases:
- 처음 원소가 k개보다 적은 경우 -> k개가 찰 때까지 빼지 않는다
- 빈 배열로 시작하는 경우

Takeaways:
- 상위 k개만 담은 최소 힙을 유지하고, 새 값을 넣은 뒤 크기가 k를 넘으면 최솟값을 빼서 루트를 답으로 반환했다

Revisit? Y
"""
from typing import *
import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k 
        nums.sort()
        self.nums = nums[-k:]
        # print(self.nums) # debug
        # heapq.heapify(self.nums)


    def add(self, val: int) -> int:
        # if self.nums and len(self.nums) == self.k and val <= self.nums[0]:
        #     return self.nums[0]
        heapq.heappush(self.nums, val)
        # print(self.nums) # debug
        if len(self.nums) > self.k: 
            heapq.heappop(self.nums)
        # print(self.nums) # debug
        return self.nums[0]


if __name__ == "__main__":
    ops = ["KthLargest", "add", "add", "add", "add", "add"]
    params = [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
    expected = [None, 4, 5, 5, 8, 8]

    # 처음 원소가 k개보다 적은 경우
    ops += ["KthLargest", "add", "add", "add"]
    params += [[2, [5]], [2], [7], [6]]
    expected += [None, 2, 5, 6]

    # 빈 배열로 시작하는 경우
    ops += ["KthLargest", "add"]
    params += [[1, []], [3]]
    expected += [None, 3]

    obj = None
    for op, pr, exp in zip(ops, params, expected):
        if op == "KthLargest":
            obj = KthLargest(*pr)
            continue
        got = getattr(obj, op)(*pr)
        print(("OK " if got == exp else "FAIL ") + f"{op}{pr} -> {got} (expected {exp})")
