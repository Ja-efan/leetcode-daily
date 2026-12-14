"""
LC 66 - Plus One
Link: https://leetcode.com/problems/plus-one/
Difficulty: Easy
Topics: Array,Math

Approach:
- 끝자리에 1을 더하고, 10 이상이면 현재 자리를 % 10으로 두고 앞자리에 1을 더하며 넘김이 없을 때까지 앞으로 이동
- 맨 앞자리에서 넘기면 insert(0, 1)로 자리를 추가

Time / Space: O(n) / O(1)

Edge cases:
- 모든 자리가 9인 경우 (자리 수 증가: [9, 9, 9] -> [1, 0, 0, 0])
- 중간 자리에서 넘김이 멈추는 경우 ([1, 2, 9] -> [1, 3, 0])

Takeaways:
- 뒤에서부터 자리 넘김을 처리하고, 맨 앞까지 넘기면 insert(0, 1)로 한 자리를 추가했다

Revisit? N
"""

from typing import *


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # digits[-1] += 1 
        # if digits[-1] += 1 이 9보다 크면 앞자리로 넘김 
        # 넘김이 일어나지 않을 때까지 반복 
        
        n = len(digits)-1
        digits[n] += 1 
        
        if digits[n] <= 9: 
            return digits
        
        # digits[n] >= 10 
        # 앞자리로 넘김 
        while True : 
            if digits[n] <= 9: 
                break 
            
            # 현재 위치에 mod 10 값을 할당
            digits[n] %= 10 
            
            # 다음 위치 (n-1) 에 += 1
            if n == 0: 
                digits.insert(0, 1)
            else: 
                digits[n-1] += 1
            n -= 1
            
            
        return digits

        

        
        
                
        


if __name__ == "__main__":
    cases = [
        (([1, 2, 3],), [1, 2, 4]),
        (([4, 3, 2, 1],), [4, 3, 2, 2]),
        (([9],), [1, 0]),
        (([1, 9],), [2, 0]),
        (([1, 2, 9],), [1, 3, 0]),
        (([1, 9, 9],), [2, 0, 0]),
        (([9, 9, 9],), [1, 0, 0, 0]),
        (([0],), [1]),
    ]
    for args, expected in cases:
        got = Solution().plusOne(*args)
        print("OK " if got == expected else "FAIL", args, got, expected)
