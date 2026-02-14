---
# BFS (너비 우선 탐색)

## 전문 설명
그래프/트리에서 시작점과 가까운 노드부터 층(레벨) 단위로 탐색하는 방법이다. 보통 큐로 구현한다.

## 쉬운 설명
물결이 퍼지듯 **가까운 곳부터** 차례로 넓게 퍼져 나가는 방식이다.

## 실생활 비유
지하철역에서 '한 번 환승', '두 번 환승'처럼 **거리(단계)가 짧은 순서**로 찾는 느낌이다.

## 간단한 코드 예시
```python
# 파이썬 예제
# 파이썬 예제
from collections import deque
graph = {1: [2, 3], 2: [4], 3: [], 4: []}
visited = set([1])
q = deque([1])
while q:
    v = q.popleft()
    for nxt in graph[v]:
        if nxt not in visited:
            visited.add(nxt)
            q.append(nxt)
print(visited)  # {1, 2, 3, 4}
```

## 언제 사용하나요?
- 최단 거리(간선 가중치가 같을 때) 문제
- 단계별 탐색(레벨 순회)이 필요할 때

---
