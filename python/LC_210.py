"""
LC 210 - Course Schedule II
Link: https://leetcode.com/problems/course-schedule-ii/
Difficulty: Medium
Topics: Graph, Topological Sort

Approach:
- 과목별 남은 선수 과목 수와 [선수 과목 -> 영향을 받는 과목] 목록을 만든다
- 선수 과목 수가 0인 과목부터 꺼내 순서에 넣고, 영향을 받는 과목의 수를 줄여 0이 되면 후보에 넣는다

Time / Space: O(V+E) / O(V+E)

Edge cases:
- 사이클이 있으면 순서에 들어간 과목 수가 numCourses보다 적으므로 [] 반환
- 선수 관계가 없으면 모든 과목이 처음부터 후보

Takeaways:
- 선수 과목 수가 0인 과목부터 꺼내 순서에 넣고, 다음 과목의 수를 줄이며, 넣은 과목 수가 전체와 같을 때만 순서를 반환했다

Revisit? N
"""

from typing import *


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # 과목: 남은 우선 과목 수
        # 과목: 영향을 받는 과목 리스트 

        from collections import defaultdict 
        num_pre_courses = [0 for _ in range(numCourses)]
        dependency = defaultdict(list)
        for course, pre in prerequisites:
            num_pre_courses[course] += 1
            dependency[pre].append(course)

        courses = [course for course in range(numCourses) if num_pre_courses[course] == 0]

        finished = list()
        while courses: 
            course = courses.pop() 
            finished.append(course)
            for next_course in dependency[course]: 
                num_pre_courses[next_course] -= 1
                if num_pre_courses[next_course] == 0: 
                    courses.append(next_course)

        return finished if len(finished) == numCourses else []


def is_valid(n, prereqs, order, possible=True):
    # 답이 여러 개일 수 있으므로 순서가 유효한지로 검사한다.
    if not possible:
        return order == []
    if not order or sorted(order) != list(range(n)):
        return False
    pos = {c: i for i, c in enumerate(order)}
    return all(pos[b] < pos[a] for a, b in prereqs)


if __name__ == "__main__":
    cases = [
        (2, [[1, 0]], True),
        (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
        (1, [], True),
        (2, [], True)
    ]
    for n, prereqs, possible in cases:
        got = Solution().findOrder(n, prereqs)
        print("OK" if is_valid(n, prereqs, got, possible) else "FAIL", n, prereqs, "->", got)
