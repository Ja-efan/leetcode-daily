"""
LC 226 - Invert Binary Tree
Link: https://leetcode.com/problems/invert-binary-tree/
Difficulty: Easy
Topics: Tree,BFS/DFS

Approach:
- Solution (BFS): 큐로 루트부터 레벨 순서로 순회하며 각 노드의 left/right를 맞바꾸고, 자식을 큐에 추가한다.
- SolutionStack (DFS): 큐 대신 스택(list)을 쓰고 pop()으로 꺼내 같은 방식으로 맞바꾼다.
- SolutionRecursion (DFS): 좌우 서브트리를 각각 재귀로 뒤집은 결과를 서로 반대편 자식으로 붙인다.

Time / Space:
- Solution: O(n) / O(w)  (w = 트리의 최대 너비)
- SolutionStack: O(n) / O(h)  (h = 트리 높이)
- SolutionRecursion: O(n) / O(h)  (재귀 호출 스택)

Edge cases:
- root가 None인 빈 트리
- 자식이 없는 리프 노드

Takeaways:
- BFS로 노드마다 left/right를 맞바꿔 트리를 뒤집었고, 자료구조를 스택으로 바꾸거나 재귀로 풀어도 같은 결과가 나왔다.

Revisit? N
"""

from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(vals):
    if not vals:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = nodes[::-1]
    root = kids.pop()
    for n in nodes:
        if n:
            if kids: n.left = kids.pop()
            if kids: n.right = kids.pop()
    return root


def to_list(root):
    out, q = [], [root]
    while q:
        n = q.pop(0)
        if n:
            out.append(n.val); q += [n.left, n.right]
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        # 기존의 binary tree 를 뒤집는다.
        # 큰 값의 노드를 왼쪽 자식으로, 작은 값의 노드를 오른쪽 자식으로 
        
        # root 부터 한 깊이씩 내려가면서 왼쪽 서브트리를 오른쪽 서브트리로, 
        # 오른쪽 서브트리를 왼쪽 서브트리로 이동 
        # queue 활용
        if root is None: 
            return root
        
        from collections import deque
        que = deque([root])
    
        while que: 
            node = que.popleft() 
            if node.right is None and node.left is None:
                continue 
            node.right, node.left = node.left, node.right
            if node.right is not None: 
                que.append(node.right)
            if node.left is not None: 
                que.append(node.left)
            
        return root
    
class SolutionStack: 
    def invertTree(self, root: TreeNode | None) -> TreeNode | None: 
        if root is None: 
            return root 
        
        stack = [root]
        
        while stack: 
            node = stack.pop() 
            if node.right is None and node.left is None: 
                continue 
            node.right, node.left = node.left, node.right 
            
            if node.right is not None:
                stack.append(node.right)
                
            if node.left is not None: 
                stack.append(node.left)
                
        return root
    
    
class SolutionRecursion: 
    def invertTree(self, root: TreeNode | None) -> TreeNode | None: 
        if root is None: 
            return root 
        
        def swap(node): 
            if node is None: 
                return node
            if node.right is None and node.left is None: 
                return node
            node.right, node.left = swap(node.left), swap(node.right)
            return node 
        
        return swap(root)

if __name__ == "__main__":
    cases = [([4,2,7,1,3,6,9], [4,7,2,9,6,3,1]), ([2,1,3], [2,3,1]), ([], [])]
    for arg, exp in cases:
        got = to_list(Solution().invertTree(build(arg)))
        print("OK " if got == exp else "FAIL", arg, got, exp)
