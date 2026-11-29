"""
LC 383 - Ransom Note
Link: https://leetcode.com/problems/ransom-note/
Difficulty: Easy
Topics: HashMap,String

Approach:
- 두 문자열을 Counter로 세고, ransomNote의 글자마다 magazine에 있는지와 개수가 충분한지 비교한다.

Time / Space: O(N+M) / O(1)  (N = len(ransomNote), M = len(magazine), 문자 종류는 소문자 26개)

Edge cases:
- magazine에 없는 글자
- 글자는 있지만 개수가 부족한 경우

Takeaways:
- Counter 두 개로 글자 개수를 세어 ransomNote의 글자별 필요 개수가 magazine보다 많은지 비교했다.

Revisit? N
"""
from typing import *

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # magazine 에 주어진 letters 를 한 번 씩만 사용해서 ransomNote를 완성할 수 있으녀 True, 불가하면 False 
        # ransomNote의 글자 종류 <= magazine의 글자 종류 
        # Counter 사용 
        
        from collections import Counter 
        r_counter = Counter(ransomNote)
        m_counter = Counter(magazine)
        
        for r in r_counter:
            # r 이 m_counter에 있는지 확인하고, 개수도 이상인지 확인 
            # 루프는 문자 종류(최대 26)만큼, 조회는 O(1). 전체 시간 복잡도는 Counter 생성이 지배하는 O(N+M), N = len(ransomNote), M = len(magazine)
            if r not in m_counter or r_counter[r] > m_counter[r]: 
                return False
        
        return True


if __name__ == "__main__":
    cases = [(("a", "b"), False), (("aa", "ab"), False), (("aa", "aab"), True)]
    for args, expected in cases:
        got = Solution().canConstruct(*args)
        print("OK " if got == expected else "FAIL ", args, got, expected)
