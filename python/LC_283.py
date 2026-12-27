"""
LC 283 - Move Zeroes
Link: https://leetcode.com/problems/move-zeroes/
Difficulty: Easy
Topics: Two Pointers,Array

Approach:
- 앞에서부터 순회하며 지금까지 나온 0의 개수(nz)를 세고, 0이 아닌 값은 nz칸 앞으로 당긴다.
- 순회가 끝나면 뒤에서부터 nz개를 0으로 채운다.

Time / Space: O(n) / O(1)

Edge cases:
- 0이 없는 배열(nz = 0), 전부 0인 배열, 원소가 1개인 배열

Takeaways:
- 앞에 나온 0의 개수만큼 0이 아닌 값을 당기고 남은 뒤쪽을 0으로 채웠다

Revisit? Y
"""
from typing import *


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nz = 0 
        for i in range(len(nums)):
            if nums[i] == 0: 
                nz += 1 
            else: 
                nums[i-nz] = nums[i]

        for i in range(1, nz+1): 
            nums[-i] = 0
        
        
            


if __name__ == "__main__":
    cases = [
        ([0,1,0,3,12], [1,3,12,0,0]),
        ([0], [0]),
    ]
    for arr, exp in cases:
        nums = list(arr)
        Solution().moveZeroes(nums)
        print("OK " if nums == exp else "FAIL ", arr, nums, exp)
