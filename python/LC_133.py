"""
LC 133 - Clone Graph
Link: https://leetcode.com/problems/clone-graph/
Difficulty: Medium
Topics: BFS/DFS

Approach:
- BFS로 원본 그래프를 돌면서 원본 노드 -> 복사본 노드 dict를 방문 체크로 같이 쓴다.
- 이웃을 처음 만나면 복사본을 만들어 dict에 넣고 큐에 넣고, 현재 복사본의 neighbors에 이웃 복사본을 붙인다.

Time / Space: O(V+E) / O(V)

Edge cases:
- node가 None (빈 그래프) -> None 반환
- 이웃이 없는 단일 노드

Takeaways:
- 원본->복사본 dict를 방문 체크로 쓰는 BFS로 노드를 복사하고 이웃 연결을 채웠다

Revisit? Y
"""

from typing import *


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None: return None 
        node_dict = dict() # node -> new_node 
        new_root = Node(val=node.val) # copy root node 
        node_dict[node] = new_root # fill dict 
        from collections import deque 
        que = deque([node]) # queue for BFS 
        while que: 
            curr = que.popleft()  # curr node 
            for adj in curr.neighbors:  # scan adj nodes 
                if adj not in node_dict:  # if adj is not visited 
                    new_adj = Node(val=adj.val)  # copy node 
                    node_dict[adj] = new_adj  # visit check 
                    que.append(adj)  # push 
                node_dict[curr].neighbors.append(node_dict[adj])  # 현재 노드의 copy 본 인접리스트에 copy 된 이웃 노드 추가 
                
        
        return new_root
            


def build(adj):
    if not adj:
        return None
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, ns in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in ns]
    return nodes[0]


def to_adj(node):
    if node is None:
        return []
    seen = {}
    stack = [node]
    seen[node.val] = node
    while stack:
        cur = stack.pop()
        for nb in cur.neighbors:
            if nb.val not in seen:
                seen[nb.val] = nb
                stack.append(nb)
    return [[nb.val for nb in seen[k].neighbors] for k in sorted(seen)]


if __name__ == "__main__":
    cases = [
        ([[2, 4], [1, 3], [2, 4], [1, 3]], [[2, 4], [1, 3], [2, 4], [1, 3]]),
        ([[]], [[]]),
        ([], []),
    ]
    for adj, expected in cases:
        orig = build(adj)
        got = Solution().cloneGraph(orig)
        ok = to_adj(got) == expected and (got is None or got is not orig)
        print("OK " if ok else "FAIL", adj, "->", to_adj(got), "expected", expected)
