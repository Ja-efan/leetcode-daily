"""
LC 3 - Longest Substring Without Repeating Characters
Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
Difficulty: Medium
Topics: Sliding Window, HashMap, String

Approach:
- l, r 포인터로 윈도우를 오른쪽으로 넓히며 윈도우 집합(check)에 s[r]이 있으면
  last_index[s[r]] + 1 로 l을 옮기고, 매 단계 윈도우 길이의 최댓값을 갱신한다.

Time / Space: O(n·σ) / O(σ)   (σ = 문자 종류 수, 상수이므로 사실상 O(n))

Edge cases:
- 중복 문자가 윈도우 안에 있을 때만 l을 이동 (윈도우 밖의 이전 위치는 무시)
- 모든 문자가 같은 경우("bbbbb"), 중복이 윈도우 중간에 있는 경우("pwwkew")
- 빈 문자열은 처리하지 않음 (s[0] 접근)

Takeaways:
- l, r 포인터로 윈도우를 넓히다 중복이 나오면 마지막 등장 위치 + 1 로 l을 옮겼다

Revisit? N
"""

from typing import *


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = r = 0 
        n = len(s)
        last_index = dict()
        last_index[s[0]] = 0
        max_length = 0 
        while r < n:
            max_length = max(max_length, len(s[l:r+1]))
            # print(max_length)
            
            check = set(s[l:r+1]) # 검사용 집합
            # print(check)
            r += 1 # 오른쪽 포인터 이동 
            if r == n:
                break
            
            # l 이동조건 : check 에 s[r]이 존재하는경우 
            if s[r] in check: 
                l = last_index[s[r]] + 1
            
            last_index[s[r]] = r
            
        return max_length
            


if __name__ == "__main__":
    sol = Solution()
    cases = [
        (("abcabcbb",), 3),
        (("bbbbb",), 1),
        (("pwwkew",), 3),
    ]
    for args, expected in cases:
        result = sol.lengthOfLongestSubstring(*args)
        print("OK " if result == expected else "FAIL", args, "->", result, "expected", expected)
