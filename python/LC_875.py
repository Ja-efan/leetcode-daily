"""
LC 875 - Koko Eating Bananas
Link: https://leetcode.com/problems/koko-eating-bananas/
Difficulty: Medium
Topics: Binary Search, Array

Approach:
- 먹는 속도 k를 1 ~ max(piles) 범위에서 이분 탐색한다.
- can_finish(k)로 각 더미의 ceil(pile / k) 합이 h 이하인지 확인해, 되면 high = mid, 안 되면 low = mid + 1로 좁힌다.

Time / Space: O(n log m) / O(1)  (n = len(piles), m = max(piles))

Edge cases:
- h == len(piles)면 답은 max(piles) (high 초기값)
- 더미가 k로 나누어떨어지지 않으면 한 시간을 더 쓴다 (ceil)

Takeaways:
- 속도 k를 1 ~ max(piles)에서 이분 탐색하며 다 먹을 수 있으면 high를 줄이고 아니면 low를 올렸다

Revisit? Y
"""

from typing import *
import math 


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def can_finish(k): 
            total = 0 
            for pile in piles: 
                total += math.ceil(pile / k)
            return total <= h 
        

        low = 1 
        high = max(piles)
        while low < high: 
            mid = (low + high) // 2
            if can_finish(mid): 
                high = mid
            else: 
                low = mid + 1
                
        return low
            


if __name__ == "__main__":
    sol = Solution()
    cases = [
        (([3, 6, 7, 11], 8), 4),
        (([30, 11, 23, 4, 20], 5), 30),
        (([30, 11, 23, 4, 20], 6), 23),
    ]
    for args, expected in cases:
        result = sol.minEatingSpeed(*args)
        print("OK " if result == expected else "FAIL", args, "->", result, "expected", expected)
