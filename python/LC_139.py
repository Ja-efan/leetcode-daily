"""
LC 139 - Word Break
Link: https://leetcode.com/problems/word-break/
Difficulty: Medium
Topics: DP

Approach:
- wordDict를 set으로 바꾸고, dp[i] = s[:i]를 단어들로 나눌 수 있는지로 둔다.
- dp[0] = True에서 시작해, j < i 중 dp[j]가 True이고 s[j:i]가 사전에 있으면 dp[i] = True.

Time / Space: O(n^3) / O(n + m*k)  (n = len(s), 슬라이싱·해시가 O(n); m*k = 사전 글자 수 합)

Edge cases:
- 빈 접두사 dp[0] = True로 첫 단어부터 이어붙일 수 있게 함
- 단어 재사용 가능(set 멤버십만 확인)

Takeaways:
- dp[i]를 s[:i]가 분할 가능한지로 두고, 앞부분 dp[j]가 True이고 s[j:i]가 사전에 있으면 True로 채웠다

Revisit? Y
"""
from typing import *


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # 주어진 문자열 s 를 wordDict 에 있는 단어들로만 구성할 수 있는가 ?
        
        # DP 
        # s[0:i]는 0..j, j+1..i (j<i) 의 앞 뒤 부분이 모두 wordDict 에 존재하면 구성 가능하다. 
        # List 2 Set - O(1)
        word_dict = set(wordDict)
        dp = [False for _ in range(len(s) + 1)]
        dp[0] = True
        # dp[i] 에는 '앞에서 i번째 글자까지는 단어들로 나눌 수 있나?' 를 저장한다. 
        
        for i in range(1, len(s)+1): 
            for j in range(i): 
                # print(s[j:i])
                if dp[j] and s[j:i] in word_dict: 
                    dp[i] = True 
        
        # print(dp)
        return dp[-1]

if __name__ == "__main__":
    cases = [
        (("leetcode", ["leet", "code"]), True),
        (("applepenapple", ["apple", "pen"]), True),
        (("catsandog", ["cats", "dog", "sand", "and", "cat"]), False),
    ]
    for args, exp in cases:
        got = Solution().wordBreak(*args)
        print("OK " if got == exp else "FAIL ", args, got, exp)
