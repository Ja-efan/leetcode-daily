"""
LC 169 - Majority Element
Link: https://leetcode.com/problems/majority-element/
Difficulty: Easy
Topics: Array,HashMap

Approach:
- Solution: Counter로 값별 개수를 센 뒤 most_common(1)로 가장 많은 값을 반환
- SolutionSpaceCost: 후보값과 개수만 두고, 같은 값이면 +1, 다른 값이면 -1로 서로 다른 값을 짝지어 지운다. 개수가 0이 되면 다음 값을 새 후보로 둔다

Time / Space:
- Solution: O(n) / O(n)
- SolutionSpaceCost: O(n) / O(1)

Edge cases:
- 원소가 하나뿐인 배열

Takeaways:
- 과반 원소는 서로 다른 값끼리 짝지어 지워도 남는다는 점을 이용해 후보값과 개수만으로 풀었다

Revisit? N
"""
from typing import *


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import Counter 
        counter = Counter(nums)
        major_element = counter.most_common(1)
        return major_element[0][0]
    
    
class SolutionSpaceCost: 
    def majorityElement(self, nums: List[int]) -> int: 
        dummy = [nums.pop(), 1]
        # print(dummy)
        while nums: 
            n = nums.pop() 
            if n == dummy[0]: 
                dummy[1] += 1
            else: 
                dummy[1] -= 1
                if dummy[1] == 0:
                    dummy = [nums.pop(), 1]
                    
        # print(nums, dummy)
        
        return dummy[0]
                 
                
            
            


if __name__ == "__main__":
    cases = [
        (([3,2,3],), 3),
        (([2,2,1,1,1,2,2],), 2),
    ]
    for args, exp in cases:
        # got = Solution().majorityElement(*args)
        got = SolutionSpaceCost().majorityElement(*args)
        print("OK " if got == exp else "FAIL ", args, got, exp)
