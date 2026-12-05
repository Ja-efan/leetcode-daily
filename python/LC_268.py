"""
LC 268 - Missing Number
Link: https://leetcode.com/problems/missing-number/
Difficulty: Easy
Topics: Array,Math

Approach:
- 0부터 n까지의 합 n*(n+1)//2 에서 nums 의 합을 뺐다

Time / Space: O(n) / O(1)

Edge cases:
- 빠진 수가 0 이거나 n 인 경우

Takeaways:
- 0부터 n까지의 합 공식에서 nums 의 합을 빼 빠진 수를 구했다

Revisit? N
"""

from typing import *

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # nums = set(nums)
        # for n in range(len(nums)+1):
        #     if n not in nums:
        #         return n 
        
        n = len(nums)
        expected = n*(n+1) // 2
        
        # print(expected)
        total = sum(nums)
        # print(total)
        return expected - total        

if __name__ == "__main__":
    s = Solution()
    cases = [(([3,0,1],), 2), (([0,1],), 2), (([9,6,4,2,3,5,7,0,1],), 8)]
    for args, exp in cases:
        got = s.missingNumber(*args)
        print("OK " if got == exp else "FAIL ", args, got, exp)
