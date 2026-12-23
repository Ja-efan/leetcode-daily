"""
LC 98 - Validate Binary Search Tree
Link: https://leetcode.com/problems/validate-binary-search-tree/
Difficulty: Medium
Topics: Tree,BFS/DFS

Approach:
- 재귀(DFS)로 내려가며 노드 값이 허용 범위 (lower, upper) 안에 있는지 확인
- 왼쪽 자식은 upper를, 오른쪽 자식은 lower를 현재 노드 값으로 갱신
- (복습, SolutionRevisit) 같은 방식으로 다시 구현

Time / Space: O(n) / O(h) (h: 트리 높이, 최악 O(n))

Edge cases:
- 빈 노드는 True
- 같은 값은 BST가 아니므로 양쪽 모두 < 로 비교
- 초기 범위를 -inf, inf 로 두어 32비트 정수 끝값도 처리

Takeaways:
- 노드마다 허용 범위 (lower, upper) 를 넘겨주며, 왼쪽은 upper를 오른쪽은 lower를 현재 값으로 좁혀 확인했다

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
    nodes = [None if v is None else TreeNode(v) for v in vals]
    kids = nodes[1:]
    i = 0
    for nd in nodes:
        if nd is None:
            continue
        if i < len(kids):
            nd.left = kids[i]; i += 1
        if i < len(kids):
            nd.right = kids[i]; i += 1
    return nodes[0]


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        n_inf = -float('inf')
        inf = float('inf')
        
        def check(node, lower, upper): 
            if node is None: 
                return True
            if not (lower < node.val < upper): 
                return False 
            
            left_ok = check(node.left, lower=lower, upper=node.val)
            right_ok = check(node.right, lower=node.val, upper=upper)
            
            return True if left_ok and right_ok else False


        return check(root, n_inf, inf)


class SolutionRevisit: 
    def isValidBST(self, root: Optional[TreeNode]) -> bool: 

        def check_subtree(node, lower, upper):
            if node is None: return True 
            if not (lower < node.val < upper): return False  
            

            left_ok = check_subtree(node.left, lower=lower, upper=node.val)
            right_ok = check_subtree(node.right, lower=node.val, upper=upper) 
            
            return True if right_ok and left_ok else False 

        return check_subtree(root, lower=-float("inf"), upper=float("inf"))

    
if __name__ == "__main__":
    cases = [
        ((build([2, 1, 3]),), True),
        ((build([5, 1, 4, None, None, 3, 6]),), False),
    ]
    for args, expected in cases:
        # got = Solution().isValidBST(*args)
        got = SolutionRevisit().isValidBST(*args)
        print("OK " if got == expected else "FAIL", args, got, expected)
