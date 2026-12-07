"""
LC 994 - Rotting Oranges
Link: https://leetcode.com/problems/rotting-oranges/
Difficulty: Medium
Topics: BFS/DFS

Approach:
- 처음에 썩은 오렌지 위치를 모두 모으고 신선한 오렌지 수를 센다.
- 썩은 오렌지 전부를 시작점으로 두 스택으로 레벨을 나눠 BFS하며, 새로 썩은 오렌지가 있는 레벨마다 minutes를 1 올린다.
- 끝났을 때 신선한 오렌지가 남아 있으면 -1, 아니면 minutes를 반환한다.

Time / Space: O(MN) / O(MN)

Edge cases:
- 신선한 오렌지가 없으면 0을 반환한다. ([[0,2]])
- 썩은 오렌지가 닿지 못하는 신선한 오렌지가 있으면 -1을 반환한다.
- 행과 열 길이가 다른 격자는 범위 검사에서 행은 M, 열은 N을 쓴다.

Takeaways:
- 썩은 오렌지 전부를 시작점으로 두 스택을 번갈아 쓰며 BFS하고, 레벨마다 분을 올려 신선한 오렌지 수가 0인지로 -1을 판단했다.

Revisit? N
"""

from typing import *


class Solution:
    
    def orangesRotting(self, grid: list[list[int]]) -> int:
        # 얼마만에 전체 오렌지가 상하는지 반환 
        # 상하지 않는 오렌지가 존재한다면 -1 반환
        # two stacks 
        
        # BFS 
        M = len(grid)
        N = len(grid[0])
        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        # 주어진 grid 내에서 상한 오렌지 위치를 찾는다. 
        rottens = list() 
        fresh = 0
        for i in range(M):
            for j in range(N):
                if grid[i][j] == 2: 
                    rottens.append((i, j))
                elif grid[i][j] == 1: 
                    fresh += 1
        # print(len(rottens))
        
        minutes = 0
        next_stack = list() 
        while rottens: 
            while rottens: 
                rotten = rottens.pop() 
                for dr, dc in directions: 
                    nr, nc = rotten[0] + dr, rotten[1] + dc 
                    if 0 <= nr < M and 0 <= nc < N and grid[nr][nc] == 1: 
                        grid[nr][nc] = 2 
                        fresh -= 1
                        next_stack.append((nr, nc))
            
            if next_stack: 
                minutes += 1
            rottens, next_stack = next_stack, []
        # print(fresh)
        return minutes if fresh == 0 else -1
        


if __name__ == "__main__":
    cases = [
        (([[2,1,1],[1,1,0],[0,1,1]],), 4),
        (([[2,1,1],[0,1,1],[1,0,1]],), -1),
        (([[0,2]],), 0),
    ]
    for args, expected in cases:
        got = Solution().orangesRotting(*args)
        print("OK " if got == expected else "FAIL", args, got, expected)
