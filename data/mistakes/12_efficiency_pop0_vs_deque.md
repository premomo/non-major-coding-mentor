# 실수 12: `pop(0)`로 큐 구현하기

## 설명
큐처럼 앞에서 꺼내려고 리스트의 `pop(0)`을 쓰는 실수.

## 왜 틀렸나?
`pop(0)`은 요소들을 앞으로 당겨야 해서 O(N)이다. 반복되면 시간 초과가 난다.

## 올바른 방법
```python
# 나쁜 예
q = []
q.append(1); q.append(2)
x = q.pop(0)

# 좋은 예: deque 사용
from collections import deque
q = deque()
q.append(1); q.append(2)
x = q.popleft()
```

## 주의사항
- 스택: list의 `append/pop()`
- 큐: `collections.deque`

---
