"""
LC 208 - Implement Trie (Prefix Tree)
Link: https://leetcode.com/problems/implement-trie-prefix-tree/
Difficulty: Medium
Topics: Trie,Design

Approach:
- dict 기반 Node(children, is_end)를 만들어 글자마다 내려가며 insert, search, startsWith를 구현했다.

Time / Space: O(L) per operation / O(총 글자 수)

Edge cases:
- 중간에 글자가 없으면 search와 startsWith 모두 즉시 False
- 같은 단어를 중복 insert해도 노드를 새로 만들지 않고 is_end만 True로 둔다

Takeaways:
- 노드마다 children dict와 is_end를 두고 글자를 따라 내려가는 Trie로 구현했다.

Revisit? N
"""

from typing import *


class Trie:
    class Node: 
        def __init__(self): 
            self.children: dict[str, "Trie.Node"] = {} 
            self.is_end: bool = False 

    def __init__(self):
        self.root = Trie.Node() 
        
    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word: 
            if ch not in cur.children: 
                cur.children[ch] = Trie.Node() 
            cur = cur.children[ch]
        cur.is_end = True 
            
    def search(self, word: str) -> bool:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return cur.is_end

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return True


class TrieRevisit: 
    class Node: 
        def __init__(self): 
            self.children = dict() 
            self.is_end = False 

    def __init__(self): 
        self.root = Trie.Node() 

    def insert(self, word: str) -> None: 
        cur = self.root 
        for ch in word: 
            if ch not in cur.children: 
                cur.children[ch] = Trie.Node() 
            cur= cur.children[ch]
        cur.is_end = True 

    def search(self, word: str) -> bool: 
        cur = self.root 
        for ch in word: 
            if ch not in cur.children: 
                return False 
            cur = cur.children[ch]
        return cur.is_end

    
    def startsWith(self, prefix: str) -> bool: 
        cur = self.root 
        for ch in prefix:
            if ch not in cur.children:
                return False 
            cur = cur.children[ch]
        return True



if __name__ == "__main__":
    ops = ["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
    params = [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
    expected = [None, None, True, False, True, None, True]
    obj = None
    for i, (op, pa) in enumerate(zip(ops, params)):
        if op == "Trie":
            # obj = Trie()
            obj = TrieRevisit()
            got = None
        else:
            got = getattr(obj, op)(*pa)
        print("OK " if got == expected[i] else "FAIL ", op, pa, got, expected[i])
