# Revisit

| LC ID | Title | Difficulty | 이유 | 재풀이 예정일 | 재풀이 결과 | 개선점 |
|---:|---|---|---|---|---|---|
| 645 | Set Mismatch | Easy | 파일에 Revisit Y. 더 효율적인 접근(배열 한 번 순회) 필요 | 2026-11-10 | set 풀이 (SolutionVer2), 2회 순회, AC | 추가 공간 O(1) 풀이를 다음에 시도 |
| 636 | Exclusive Time of Functions | Medium | 30분 소요, end 시점에 stack top 시작 시간 갱신을 놓침 | 2026-12-28 |  |  |
| 1 | Two Sum | Easy | 이중 for문 O(N^2) 풀이만 있음. HashMap 한 번 순회 O(N) 풀이로 다시 | 2026-11-09 | 해시맵 풀이 (2회 순회), 30분, AC | 한 번 순회 풀이(찾고 나서 넣기)를 다음에 시도 |
| 448 | Find All Numbers Disappeared in an Array | Easy | 파일에 `Revisit? Y/N`로 미정. 현재 set 사용 O(N) 공간, 추가 공간 O(1) 풀이 시도 여부 결정 | 미정 | | |
| 15 | 3Sum | Medium | set 없이 left/right 중복 건너뛰기 방식으로 다시 풀기 | 2026-12-15 | set 없이 left/right 건너뛰기 풀이 (SolutionRevisit), 30분, AC | 건너뛰기 뒤 무조건 한 칸 이동을 빠뜨려 무한루프가 났고, 힌트와 수도코드를 보고 완성 |
| 206 | Reverse Linked List | Easy | 코드 작성이 막혀 접근 설명을 듣고 풀었음. 혼자서 다시 풀기 | 2026-12-20 |  |  |
| 78 | Subsets | Medium | combinations로 풀어 열거 로직(선택 후 되돌리기)을 직접 구현하지 않음. 반환에 튜플이 섞인 채 통과 | 미정 | 2026-12-21: 넣는다/안 넣는다 재귀로 풀이 (SolutionRevisit), 15분, AC | 매 호출마다 기록해 중복이 생겼고, 기록 시점은 힌트를 받아 도달. 시간 복잡도를 O(n * n!)로 잘못 분석(실제 O(n * 2^n)). 힌트 없이 기록 시점을 찾고 append/pop과 복사로 구현하는지 확인 |
| 136 | Single Number | Easy | 30분 소요(제한 20분). 처음 풀이(Counter)가 추가 공간 O(1) 조건을 못 지켰고, XOR 풀이는 힌트를 받고 도달 | 2026-12-19 |  |  |
| 543 | Diameter of Binary Tree | Easy | 20분 소요(제한 20분), 개념 정리에 시간을 씀. 높이 반환 + left+right 갱신 패턴을 도움 없이 재현되는지 확인 | 2026-12-26 | 같은 방식으로 재현 (SolutionRevisit), 15분, AC |  |
| 207 | Course Schedule | Medium | 그래프 방향을 반대로 저장해 막혔고 힌트를 받아 도달. 복잡도를 O(n^2)/O(n)으로 잘못 분석(실제 O(V+E)/O(V+E)). 혼자 처음부터 재현되는지 확인 | 2026-12-17 | 힌트 없이 같은 방식으로 재현 (SolutionRevisit), 15분, AC. 복잡도 O(V+E)/O(V+E) 맞게 분석 | [a, b]를 pre, course로 풀어 그래프 방향은 이번에도 반대. 사이클 판별이라 통과했으며, 순서를 반환하는 210에서 확인 |
| 347 | Top K Frequent Elements | Medium | 주제는 Heap인데 sort로 풀어 O(n log n). heapq(O(n log k)) 또는 버킷 정렬(O(n))로 다시 풀기 | 2026-12-25 |  |  |
| 739 | Daily Temperatures | Medium | 처음 풀이가 O(n^2)로 TLE, 스택 접근은 힌트를 받아 도달. 부등호 방향과 새 원소 push 누락 실수. 힌트 없이 대기 목록 개념을 떠올리고 같은 온도 처리를 맞추는지 확인 | 2026-12-30 | 같은 방식으로 재현 (SolutionRevisit), 15분, AC |  |
| 98 | Validate Binary Search Tree | Medium | 30분 소요. 범위를 좁혀 내려가는 방식을 혼자 다시 재현하는지 확인 | 2026-12-23 | 같은 방식으로 재현 (SolutionRevisit), 10분, AC | 재귀 호출에서 node 대신 root의 자식을 넘겨 틀렸고, 틀린 줄을 짚어준 뒤 수정 |
| 208 | Implement Trie (Prefix Tree) | Medium | 30분 소요, 도움을 받아 풀었음. 혼자서 처음부터 다시 구현되는지 확인 | 2026-12-29 | 같은 방식으로 재현 (TrieRevisit), 20분, AC |  |
| 875 | Koko Eating Bananas | Medium | 30분 소요(제한 40분). 답(속도)의 범위를 이분 탐색하는 방식을 혼자 다시 떠올리고 경계(low < high, high = mid)를 맞추는지 확인 | 2026-12-31 |  |  |
| 139 | Word Break | Medium | 15분 소요(제한 40분), AC. DP 유형을 한 번 더 익히기 위해 본인 희망으로 등록. dp 정의와 점화식을 혼자 다시 세우는지, 안쪽 j 범위를 단어 길이로 줄일 수 있는지 확인 | 2027-01-01 |  |  |
| 133 | Clone Graph | Medium | 15분 소요(제한 40분), AC. 그래프 BFS 유형을 한 번 더 익히기 위해 본인 희망으로 등록. 원본->복사본 매핑으로 방문 체크와 이웃 연결을 혼자 다시 세우는지, DFS(재귀)로도 풀 수 있는지 확인 | 2027-01-02 |  |  |
| 703 | Kth Largest Element in a Stream | Easy | 20분 소요(제한 20분). 처음에는 매번 전체 정렬로 풀었고 최소 힙은 힌트를 받아 도달. 힙 슬라이싱과 원소가 k개보다 적은 경우에서 틀렸고 add 복잡도를 O(1)로 잘못 분석(실제 O(log k)). 힌트 없이 크기 k 최소 힙을 떠올리고 구현하는지 확인 | 미정 |  |  |
| 46 | Permutations | Medium | 20분 소요(제한 40분). 처음에는 itertools.permutations로 풀었고 백트래킹은 힌트를 받아 도달. 공유 리스트를 append/remove로 바꾸고 되돌리지 않아 틀렸고, 시간 복잡도를 O(n log n), O(n^3)으로 잘못 분석(실제 O(n * n!)). 힌트 없이 append/pop과 used 배열로 되돌리는 방식까지 구현하는지 확인 | 미정 |  |  |
| 215 | Kth Largest Element in an Array | Medium | 40분 소요(제한 40분). 힙 풀이는 혼자 풀었고 Quickselect는 힌트를 받아 도달. 기준값이 후보에서 빠지지 않아 무한 루프가 났고, 정답 순위 범위와 분기 조건(if/elif)에서 틀림. 힌트 없이 세 구간으로 나누고 분기를 맞추는지, 기준값을 랜덤으로 고르는지 확인 | 미정 |  |  |
| 283 | Move Zeroes | Easy | 15분 소요(제한 20분), AC. 본인 희망으로 등록. 추가 배열 없이 제자리에서 옮기는 방식을 혼자 다시 세우는지 확인 | 미정 |  |  |
