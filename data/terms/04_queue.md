---
# 큐 (Queue)

## 전문 설명
FIFO(First-In, First-Out) 규칙을 따르는 자료구조다. 먼저 들어온 것이 먼저 나온다.

## 쉬운 설명
줄 서기처럼 **먼저 온 사람이 먼저 나가는** 방식이다.

## 실생활 비유
은행 창구에 줄 선 사람들처럼, 앞사람부터 처리된다.

## 간단한 코드 예시
```python
# 파이썬 예제
from collections import deque
q = deque()
q.append("A")   # enqueue
q.append("B")
q.append("C")
print(q.popleft())  # dequeue -> 'A'
print(list(q))      # ['B', 'C']
```

## 언제 사용하나요?
- 작업 처리 순서가 중요할 때(프린터 대기열, 메시지 처리)
- BFS처럼 **가까운 것부터** 차례로 탐색할 때

---
