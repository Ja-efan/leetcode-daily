"""
LC 215 - Kth Largest Element in an Array
Link: https://leetcode.com/problems/kth-largest-element-in-an-array/
Difficulty: Medium
Topics: Heap

Approach:
- 기준값 x(마지막 원소)보다 큰 값, 같은 값, 작은 값으로 나누고, k번째가 속한 쪽만 남겨 반복 (Quickselect)
- 작은 쪽으로 갈 때는 k에서 큰 값과 같은 값의 개수를 뺌
- (주석 처리한 첫 풀이) 최소 힙에서 n-k+1번째로 작은 값을 꺼냄, O(n + (n-k) log n) / O(1)

Time / Space: 평균 O(n), 최악 O(n^2) / O(n)

Edge cases:
- 중복 값: 같은 값을 따로 모아 x가 차지하는 순위 범위로 판단
- 원소가 1개인 경우

Takeaways:
- 기준값보다 큰 값, 같은 값, 작은 값으로 나눈 뒤 k번째가 속한 쪽만 남겨 반복했다

Revisit? Y
"""

from typing import *
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # # 정렬하지 않는 솔루션 ? heap?
        # n = len(nums)
        # k = n - k + 1
        # heapq.heapify(nums)
        # for i in range(k):
        #     if i == k-1:
        #         return nums[0]
        #     heapq.heappop(nums)

        while True: 
            # debug용 if / return 문 
            # if k == len(nums): 
            #     print(nums)
            #     return
            x = nums[-1] 
            big = list() 
            small = list()
            same = list()  

            for e in nums:
                if x < e: 
                    big.append(e)
                elif x == e: 
                    same.append(e)
                else: 
                    small.append(e)
            if len(big) >= k: 
                nums = big 
            elif k - len(big) <= len(same): 
                return x
            else: 
                nums = small 
                k = k - len(big) - len(same)


        
        


if __name__ == "__main__":
    cases = [
        (([3, 2, 1, 5, 6, 4], 2), 5), 
        (([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4),
        (([3,2,1,5,6,4], 2), 5),
        (([-1, -1], 2), -1),
        (([3, 2, 1], 3), 1),
        (([3, 3, 3, 1], 3), 3),
        (([3, 3, 3, 1], 4), 1),
        (([1, 2], 1), 2),
        (([1, 2], 2), 1),
        (([1], 1), 1),
    ]
    for args, exp in cases:
        got = Solution().findKthLargest(*args)
        print("OK " if got == exp else "FAIL ", args, got, exp)
