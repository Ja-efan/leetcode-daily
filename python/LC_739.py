"""
LC 739 - Daily Temperatures
Link: https://leetcode.com/problems/daily-temperatures/
Difficulty: Medium
Topics: Stack,Review

Approach:
- 아직 더 따뜻한 날을 못 찾은 날짜들의 (인덱스, 온도)를 스택에 쌓는다.
- 새 온도가 들어오면 스택 top이 새 온도보다 낮은 동안 pop하고, 일수(현재 인덱스 - pop한 인덱스)를 기록한 뒤 새 날짜를 push한다.

Time / Space: O(n) / O(n)

Edge cases:
- 같은 온도는 더 따뜻한 날이 아니므로 해결하지 않고 스택에 남긴다. (엄격한 < 비교)
- 끝까지 스택에 남은 날짜는 results 초기값 0 그대로 둔다.
- 온도가 계속 내려가면 스택이 최대 n까지 커진다.

Takeaways:
- 아직 답을 못 찾은 날짜를 (인덱스, 온도)로 스택에 쌓고, 더 따뜻한 날이 오면 pop하며 일수를 기록했다.

Revisit? N
"""

from typing import *


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        # 각 날짜의 온도에 대해 다음 날짜의 온도가 더 높은 날짜까지의 일수를 반환
        # 온도가 높은 날짜가 없는 경우 0을 반환
        
        # temp_diff = [0 for _ in range(len(temperatures))]
        # for i in range(1, len(temperatures)):
        #     temp_diff[i] = temperatures[i] - temperatures[i-1]
        # # print(temp_diff)
        
        # results = [0 for _ in range(len(temperatures))]
        # for day in range(len(temperatures)):
        #     total = 0 
        #     idx = 1
        #     while True:
        #         if day + idx >= len(temperatures):
        #             results[day] = idx if total > 0 else 0
        #             break 
                
        #         total += temp_diff[day + idx]
                
        #         if total > 0: 
        #             results[day] = idx
        #             break 
        #         idx += 1
                
        # return results
            
        # stack 사용 
        from collections import deque
        # temperatures = deque(temperatures)
        dq = deque([(i, temperatures[i]) for i in range(len(temperatures))])
        
        stack = [dq.popleft()]
        # print(stack)
        results = [0 for _ in range(len(temperatures))]
        
        while dq:
            next = dq.popleft() 
            next_idx = next[0]
            next_temp = next[1]
            while stack and stack[-1][1] < next_temp:
                prev = stack.pop() 
                prev_idx = prev[0]
                # prev_temp = prev[1]
                results[prev_idx] = next_idx - prev_idx
            stack.append(next)
        return results
             
class SolutionRevisit: 
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]: 
        from collections import deque 

        n = len(temperatures)
        q = deque([(i, temperatures[i]) for i in range(n)])
        warm_temps = [q.popleft()]  # stack 
        results = [0 for _ in range(n)]

        while q: 
            next = q.popleft() 
            next_index = next[0]
            next_temp = next[1]

            # 마지막 온도보다 다음 온도가 더 높을 동안 
            while warm_temps and warm_temps[-1][1] < next_temp:
                prev = warm_temps.pop() 
                prev_index = prev[0]
                results[prev_index] = next_index - prev_index 
            warm_temps.append(next) # 다음 온도를 stack에 추가 

        return results


        
        


if __name__ == "__main__":
    cases = [
        (([73,74,75,71,69,72,76,73],), [1,1,4,2,1,1,0,0]),
        (([30,40,50,60],), [1,1,1,0]),
        (([30,60,90],), [1,1,0]),
    ]
    for args, expected in cases:
        # got = Solution().dailyTemperatures(*args)
        got = SolutionRevisit().dailyTemperatures(*args)
        print("OK " if got == expected else "FAIL", args, got, expected)
